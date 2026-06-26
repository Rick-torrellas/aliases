import sys
from unittest.mock import Mock, patch

import pytest

# Puertos y dependencias requeridas para los arreglos
from src.application.drivingPorts import ExecuteCommandUseCasePort, GenerateAliasesUseCasePort
from src.domain.aggregates import TerminalCommand
from src.domain.domainExceptions import CommandExecutionError
from src.domain.entities import SubCommand
from src.domain.valueObjects.ResolvedExecutionPlan import ResolvedExecutionPlan
from src.infrastructure.drivenAdapters import (
    ConsoleInteractionAdapter,
    FileShellAliasWriterAdapter,
    InMemoryTerminalCommandRepository,
    RegexIntentInterpreterAdapter,
    SubprocessExecutionEngineAdapter,
)

# Componentes de Infraestructura a probar
from src.infrastructure.drivingAdapters import TerminalCliAdapter

# ==========================================
# 1. TESTS PARA DRIVING ADAPTERS (Entrada)
# ==========================================


class TestTerminalCliAdapter:
    """
    [PATRÓN: Driving Adapter Test]
    Verifica que el adaptador CLI de la terminal interactúe correctamente
    con los argumentos del sistema (sys.argv), invoque los casos de uso adecuados
    (ejecución o generación de alias) y maneje las excepciones de negocio.
    """

    def test_run_from_sys_args_calls_use_case_with_correct_parameters(self):
        # Arrange
        mock_execute_use_case = Mock(spec=ExecuteCommandUseCasePort)
        mock_generate_use_case = Mock(spec=GenerateAliasesUseCasePort)
        adapter = TerminalCliAdapter(
            execute_command_use_case=mock_execute_use_case, generate_aliases_use_case=mock_generate_use_case
        )

        # Simulamos los argumentos: $ script.py down "down musica"
        test_args = ["script.py", "down", "down musica"]

        # Act
        with patch.object(sys, "argv", test_args):
            adapter.run_from_sys_args()

        # Assert: Asegura que el adaptador tradujo sys.argv a parámetros del puerto
        mock_execute_use_case.execute.assert_called_once_with("down", "down musica")

    def test_run_from_sys_args_generates_aliases_successfully(self):
        # Arrange
        mock_execute_use_case = Mock(spec=ExecuteCommandUseCasePort)
        mock_generate_use_case = Mock(spec=GenerateAliasesUseCasePort)
        adapter = TerminalCliAdapter(
            execute_command_use_case=mock_execute_use_case, generate_aliases_use_case=mock_generate_use_case
        )

        test_args = ["script.py", "--generate-aliases"]

        # Act & Assert
        with patch.object(sys, "argv", test_args), pytest.raises(SystemExit) as exit_info:
            adapter.run_from_sys_args()

        assert exit_info.value.code == 0
        mock_generate_use_case.generate_aliases.assert_called_once()
        mock_execute_use_case.execute.assert_not_called()

    def test_run_from_sys_args_exits_when_insufficient_arguments(self):
        # Arrange
        mock_execute_use_case = Mock(spec=ExecuteCommandUseCasePort)
        adapter = TerminalCliAdapter(execute_command_use_case=mock_execute_use_case)

        # Argumentos insuficientes (falta la cadena de entrada)
        test_args = ["script.py", "down"]

        # Act & Assert: Debe fallar limpiamente con sys.exit(1)
        with patch.object(sys, "argv", test_args), pytest.raises(SystemExit) as exit_info:
            adapter.run_from_sys_args()

        assert exit_info.value.code == 1
        mock_execute_use_case.execute.assert_not_called()

    def test_run_from_sys_args_catches_domain_exceptions_gracefully(self):
        # Arrange
        mock_execute_use_case = Mock(spec=ExecuteCommandUseCasePort)
        mock_execute_use_case.execute.side_effect = CommandExecutionError("Error simulado")

        adapter = TerminalCliAdapter(execute_command_use_case=mock_execute_use_case)
        test_args = ["script.py", "down", "down musica"]

        # Act & Assert: Debe atraparla, imprimir el log y salir controladamente
        with patch.object(sys, "argv", test_args), pytest.raises(SystemExit) as exit_info:
            adapter.run_from_sys_args()

        assert exit_info.value.code == 1


# ==========================================
# 2. TESTS PARA DRIVEN ADAPTERS (Salida)
# ==========================================


class TestInMemoryTerminalCommandRepository:
    """
    [PATRÓN: Repository Driven Adapter Test]
    Verifica el comportamiento del almacén en memoria del estado de los agregados.
    """

    def test_save_and_find_by_alias(self, base_command: TerminalCommand):
        # Arrange
        repo = InMemoryTerminalCommandRepository()

        # Act
        repo.save(base_command)
        found_cmd = repo.find_by_alias("down")
        not_found_cmd = repo.find_by_alias("non_existent")

        # Assert
        assert found_cmd is not None
        assert found_cmd.trigger_alias == "down"
        assert found_cmd.id == base_command.id
        assert not_found_cmd is None


class TestRegexIntentInterpreterAdapter:
    """
    [PATRÓN: Service Driven Adapter Test]
    Prueba la lógica adaptativa del intérprete Regex.
    """

    @pytest.mark.parametrize(
        "user_input, expected_action, expected_subs",
        [
            ("quiero descargar musica de linkin park", "descargar", ["musica"]),
            ("DOWN VIDEO divertido", "descargar", ["video"]),
            ("buscar tutorial de python", "buscar", []),
            ("por favor haz algo aleatorio", "unknown", []),
        ],
    )
    def test_interpret_maps_raw_inputs_to_correct_intent(self, user_input, expected_action, expected_subs):
        # Arrange
        interpreter = RegexIntentInterpreterAdapter()

        # Act
        intent = interpreter.interpret(user_input)

        # Assert
        assert intent.action == expected_action
        assert intent.sub_actions == expected_subs
        assert intent.raw_input == user_input


class TestConsoleInteractionAdapter:
    """
    [PATRÓN: Human Interaction Driven Adapter Test]
    Valida que el adaptador que lee de la consola funcione correctamente.
    """

    def test_ask_user_returns_trimmed_input(self):
        # Arrange
        adapter = ConsoleInteractionAdapter()

        # Act
        with patch("builtins.input", return_value="  http://example.com/song.mp3  "):
            response = adapter.ask_user("¿Cuál es la URL?")

        # Assert
        assert response == "http://example.com/song.mp3"

    def test_ask_user_handles_keyboard_interrupt_gracefully(self):
        # Arrange
        adapter = ConsoleInteractionAdapter()

        # Act
        with patch("builtins.input", side_effect=KeyboardInterrupt):
            response = adapter.ask_user("¿Cuál es la URL?")

        # Assert
        assert response == ""


class TestSubprocessExecutionEngineAdapter:
    """
    [PATRÓN: System Engine Driven Adapter Test]
    Verifica que el motor de ejecución invoque correctamente los comandos mediante subprocesos.
    """

    def test_execute_root_plan_prints_execution(self, base_command: TerminalCommand, capsys):
        # Arrange
        engine = SubprocessExecutionEngineAdapter()
        # Creamos el plan plano que el adaptador espera recibir en producción
        root_plan = ResolvedExecutionPlan(
            trigger_alias=base_command.trigger_alias,
            execution_template=base_command.execution_template,
            arguments=[],
            is_sub_command=False,
        )

        # Act
        engine.execute_plan(root_plan)
        captured = capsys.readouterr()

        # Assert
        assert "Ejecutando plantilla final" in captured.out

    def test_execute_sub_plan_prints_execution(self, sample_sub_command: SubCommand, base_command: TerminalCommand, capsys):
        # Arrange
        engine = SubprocessExecutionEngineAdapter()
        sub_plan = ResolvedExecutionPlan(
            trigger_alias=base_command.trigger_alias,
            execution_template=sample_sub_command.execution_template,
            arguments=sample_sub_command.arguments,
            is_sub_command=True,
            sub_command_name=sample_sub_command.name,
        )

        # Act
        engine.execute_plan(sub_plan)
        captured = capsys.readouterr()

        # Assert
        assert "Ejecutando plantilla final" in captured.out


class TestFileShellAliasWriterAdapter:
    """
    [PATRÓN: Driven Adapter Test]
    Verifica que el adaptador de escritura persista funciones válidas de Bash y la caché compilada.
    """

    def test_write_aliases_writes_valid_bash_functions(self, base_command: TerminalCommand, tmp_path):
        # Arrange
        # Redirigimos el target a un directorio temporal controlado
        writer = FileShellAliasWriterAdapter()
        writer._config_dir = str(tmp_path)
        writer._output_path = str(tmp_path / "adaptive_aliases.sh")
        writer._compiled_path = str(tmp_path / "compiled_commands.py")

        # Act
        writer.write_aliases([base_command])

        # Assert
        assert (tmp_path / "adaptive_aliases.sh").exists()
        assert (tmp_path / "compiled_commands.py").exists()

        content = (tmp_path / "adaptive_aliases.sh").read_text(encoding="utf-8")
        assert "down() {" in content
        assert "sys() {" in content  # Aseguramos que NATIVE_DATA se fusiona en el .sh

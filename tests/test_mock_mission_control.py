import contextlib
import io
import unittest

from mock_mission_control import MockLunarRover, format_telemetry, run_demo


class MockMissionControlTests(unittest.TestCase):
    def test_initial_telemetry_is_green(self):
        rover = MockLunarRover(seed=42)
        telemetry = rover.telemetry()
        self.assertEqual(telemetry.position_m, 0)
        self.assertEqual(telemetry.battery_percent, 100)
        self.assertEqual(telemetry.terrain_risk, "GREEN")

    def test_command_updates_position_and_battery(self):
        rover = MockLunarRover(seed=42)
        rover.execute_command(5)
        telemetry = rover.telemetry()
        self.assertEqual(telemetry.position_m, 5)
        self.assertLess(telemetry.battery_percent, 100)

    def test_format_telemetry_includes_required_fields(self):
        rover = MockLunarRover(seed=42)
        output = format_telemetry(rover.telemetry())
        self.assertIn("Position:", output)
        self.assertIn("Battery:", output)
        self.assertIn("Temperature:", output)
        self.assertIn("Terrain risk:", output)

    def test_demo_makes_no_external_calls(self):
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            run_demo(command_distance=2, commands=2, delay=0, seed=42)
        text = output.getvalue()
        self.assertIn("No network connections are made.", text)
        self.assertIn("Final telemetry", text)


if __name__ == "__main__":
    unittest.main()

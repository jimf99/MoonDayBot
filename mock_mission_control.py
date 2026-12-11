import argparse
import random
import time
from dataclasses import dataclass


@dataclass
class RoverTelemetry:
    position_m: int
    battery_percent: int
    temperature_c: int
    distance_to_hazard_m: int

    @property
    def terrain_risk(self):
        if self.distance_to_hazard_m <= 3:
            return "RED"
        if self.distance_to_hazard_m <= 8:
            return "YELLOW"
        return "GREEN"


class MockLunarRover:
    def __init__(self, seed=None, earth_moon_delay_seconds=2.5):
        self.random = random.Random(seed)
        self.earth_moon_delay_seconds = earth_moon_delay_seconds
        self.position_m = 0
        self.battery_percent = 100
        self.temperature_c = -18

    def telemetry(self):
        distance_to_hazard_m = max(
            1,
            12 - (self.position_m % 20) // 2,
        )
        return RoverTelemetry(
            position_m=self.position_m,
            battery_percent=self.battery_percent,
            temperature_c=self.temperature_c,
            distance_to_hazard_m=distance_to_hazard_m,
        )

    def execute_command(self, distance_m):
        self.position_m += distance_m
        self.battery_percent = max(0, self.battery_percent - max(1, distance_m // 2))
        self.temperature_c += self.random.randint(-2, 2)


def format_telemetry(telemetry):
    return (
        f"Position: {telemetry.position_m} m\n"
        f"Battery: {telemetry.battery_percent}%\n"
        f"Temperature: {telemetry.temperature_c} C\n"
        f"Terrain risk: {telemetry.terrain_risk}"
    )


def run_demo(command_distance=5, commands=3, delay=2.5, seed=None):
    rover = MockLunarRover(seed=seed, earth_moon_delay_seconds=delay)

    print("MOCK LUNAR ROVER MISSION CONTROL")
    print("No network connections are made.")
    print()

    for command_number in range(1, commands + 1):
        telemetry = rover.telemetry()
        print(f"[{command_number}] Latest received telemetry")
        print(format_telemetry(telemetry))
        print(f"Simulated Earth-Moon command delay: {delay:.1f}s")

        if telemetry.terrain_risk == "RED":
            print("Command blocked: terrain is high risk.")
        else:
            print(f"Sending mock command: move {command_distance} m")
            time.sleep(delay)
            rover.execute_command(command_distance)
            print("Ghost rover: predicted position updated")

        print()

    print("Final telemetry")
    print(format_telemetry(rover.telemetry()))


def main():
    parser = argparse.ArgumentParser(description="Run a local mock lunar rover mission-control demo.")
    parser.add_argument("--distance", type=int, default=5, help="Meters per simulated command")
    parser.add_argument("--commands", type=int, default=3, help="Number of simulated commands")
    parser.add_argument("--delay", type=float, default=0.0, help="Simulated Earth-Moon delay in seconds")
    parser.add_argument("--seed", type=int, default=None, help="Optional random seed")
    args = parser.parse_args()

    run_demo(
        command_distance=args.distance,
        commands=args.commands,
        delay=args.delay,
        seed=args.seed,
    )


if __name__ == "__main__":
    main()

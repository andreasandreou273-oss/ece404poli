from __future__ import annotations

import subprocess

DRONE_CONFIGS = (
    {
        "name": "drone1",
        "instance": 0,
        "sysid": 1,
        "python_port": 14550,
        "qgc_port": 14555,
        "location": "35.147719,33.412118,50,0",
    },
    {
        "name": "drone2",
        "instance": 1,
        "sysid": 2,
        "python_port": 14560,
        "qgc_port": 14556,
        "location": "35.148500,33.413300,50,0",
    },
)


def start_simulator(drone: dict[str, object]) -> None:
    sim_command = (
        "cd ~/ardupilot/ArduCopter && "
        "sim_vehicle.py "
        f"-v ArduCopter -I{drone['instance']} -w "
        f"--sysid {drone['sysid']} "
        f"--out udp:127.0.0.1:{drone['python_port']} "
        f"--out udp:127.0.0.1:{drone['qgc_port']} "
        "--no-rebuild --console "
        f"--custom-location={drone['location']}"
    )

    subprocess.Popen(
        [
            "powershell",
            "-NoProfile",
            "-Command",
            (
                "Start-Process powershell "
                f"-ArgumentList '-NoExit', '-Command', 'wsl -d Ubuntu bash -lc \"{sim_command}\"'"
            ),
        ]
    )


def main() -> None:
    print("Starting University of Cyprus simulation...")
    print("drone1 will use Python UDP 14550 and QGroundControl UDP 14555")
    print("drone2 will use Python UDP 14560 and QGroundControl UDP 14556")

    for drone in DRONE_CONFIGS:
        print(f"Launching {drone['name']}...")
        start_simulator(drone)

    print("\nOpen QGroundControl and make sure it listens on UDP 14555 and 14556.")
    print("Then run:")
    print("python3 person_detection_scenarios.py --probabilities 0.2 0.5 0.8 --seed 7 --scan-delay 2 --altitude 10")


if __name__ == "__main__":
    main()

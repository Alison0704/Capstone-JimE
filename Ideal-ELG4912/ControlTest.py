from Machine import Machine
from States import *

def run_test(test_num, start_state, inputs, expected_cls):
    print(f"Test {test_num}: {start_state.__name__} + {inputs} → {expected_cls.__name__}")

    # Create machine and force state
    m = Machine()
    m.state = start_state()

    # Run transition
    m.event(inputs)

    # Check next state
    result = isinstance(m.state, expected_cls)

    print("Result:", "PASS" if result else f"FAIL (got {m.state.__class__.__name__})")
    print("-" * 40)

    return result

def main():
    total = 0
    passed = 0

    # 1
    total += 1
    passed += run_test(1, Idle, {"startSignal": 1}, StartUp)
    # 2
    total += 1
    passed += run_test(2, Idle, {"startSignal": 0}, Idle)
    # 3
    total += 1
    passed += run_test(3, StartUp, {"findPath": 1, "screenInactive30s": 0}, Pathfinding)
    # 4
    total += 1
    passed += run_test(4, StartUp, {"screenInactive30s": 1, "findPath": 0}, Idle)
    # 5
    total += 1
    passed += run_test(5, Pathfinding, {"batteryLow": 0, "readyToMove": 1}, Navigate)
    # 6
    total += 1
    passed += run_test(6, Pathfinding, {"batteryLow": 1}, LowPower)
    # 7
    total += 1
    passed += run_test(7, Navigate, {"cancelSignal": 1, "destinationReached": 0}, Cancel)
    # 8
    total += 1
    passed += run_test(8, Navigate, {"destinationReached": 1}, Reached)
    # 9
    total += 1
    passed += run_test(9, Navigate, {"objectFound": 1, "destinationReached": 0}, Obstructed)
    # 10
    total += 1
    passed += run_test(10, Obstructed, {"mapUpdated": 1}, Pathfinding)
    # 11
    total += 1
    passed += run_test(11, Cancel, {"findPath": 1}, Pathfinding)
    # 12
    total += 1
    passed += run_test(12, Reached, {"atChargingStation": 0, "findPath": 1}, Pathfinding)
    # 13
    total += 1
    passed += run_test(13, Reached, {"atChargingStation": 1}, Idle)
    # 14
    total += 1
    passed += run_test(14, LowPower, {"readyToMove": 1}, Navigate)

    print(f"\nPassed {passed}/{total} tests.")


if __name__ == "__main__":
    main()

# Jim-E: The Autonomous Hosting Robot

> **ELG 4913 - Electrical Engineering Design Project II**  
> University of Ottawa | Final Report | April 17, 2026

**Team:** </br>
Marie Annaëlle Alison Emilien: <https://www.linkedin.com/in/alison-emilien/> </br>
Mykhailo Selivanov: <https://www.linkedin.com/in/mykhailo-selivanov1993/> </br>
Fatoumata Tatcher Traore: <https://www.linkedin.com/in/fatoumata-traore-05b3172a5/> </br>
</br>
**Repository:** <https://github.com/Alison0704/Capstone-JimE>  
**Interface Demo:** <https://alison0704.github.io/Capstone-JimE-Interface/>

![Full prototype of Jim-E](assets/full-prototype-jime.png)

## Executive Summary

Jim-E is an autonomous hosting robot designed for indoor guest interaction and navigation. The project builds on the system-level design and simulation completed in ELG 4912, then extends it through prototype development, subsystem integration, and real-world validation in ELG 4913.

The system combines vision-based perception, RRT* path planning, and an event-driven control architecture on a low-cost robotic platform. Simulations confirmed feasibility, while the physical prototype exposed real-world constraints such as latency, sensor noise, hardware limitations, and reduced robustness compared with the ideal design.

Experimental results showed that Jim-E can perform basic autonomous navigation and user interaction in controlled environments. The project validates the feasibility of a low-cost, vision-based service robot while identifying improvements needed for a deployable system.

## Table of Contents

- [Introduction](#introduction)
- [Design Objectives and Requirements](#design-objectives-and-requirements)
- [Ideal System Specifications](#ideal-system-specifications)
- [System Design, Simulation, and Modeling](#system-design-simulation-and-modeling)
- [Prototype Definition, Performance, and Analysis](#prototype-definition-performance-and-analysis)
- [Business Case](#business-case)
- [Social, Environmental, Legal, and Ethical Impact](#social-environmental-legal-and-ethical-impact)
- [Professionalism](#professionalism)
- [Conclusion](#conclusion)
- [Future Work](#future-work)
- [Appendices](#appendices)
- [Glossary](#glossary)
- [Bibliography](#bibliography)

---

## Introduction

Modern service environments increasingly use automation to improve efficiency and user experience. In restaurants and similar venues, staff often guide customers to tables or destinations, which can introduce delays and repetitive workload.

In ELG 4912, the team developed a complete system-level design for an autonomous hosting robot. The design included battery modeling, perception pipelines, RRT* path planning, and an event-driven control system.

This ELG 4913 phase focuses on prototype implementation and validation. It presents the design, implementation, and evaluation of an autonomous hosting robot capable of guiding users to predefined indoor locations.

---

## Design Objectives and Requirements

This section defines the functional expectations, design constraints, and evaluation criteria for the Jim-E autonomous hosting robot.

### Requirements

| Item | Description |
|---|---|
| Autonomous Navigation | Robot must navigate indoor environments without human intervention. |
| User Interaction | Robot must guide users to predefined locations using an intuitive interface. |
| Obstacle Detection | Robot must detect and avoid obstacles in real time. |
| Real-Time Control | Robot must execute decisions using an event-driven control system. |
| Runtime | Robot should operate continuously for 8-10 hours. |
| Reliability | Robot should maintain consistent operation during service conditions. |

### Constraints

| Item | Description |
|---|---|
| Time | Limited to two academic semesters. |
| Budget | Use of low-cost components. |
| Processing Power | Limited real-time performance due to embedded hardware. |
| Environment | Indoor use only: flat surfaces and stable lighting. |
| Vision Limitations | Sensitive to lighting variation and visual noise. |
| Power | Limited battery capacity requiring efficiency trade-offs. |

### Criteria

| Item | Description |
|---|---|
| Navigation Accuracy | Ability to follow paths and reach destinations reliably. |
| Obstacle Avoidance | Safe and timely response to obstacles. |
| Responsiveness | Low latency in sensing, decision-making, and control. |
| Energy Efficiency | Ability to meet runtime targets. |
| System Reliability | Stable operation under varying conditions. |
| User Experience | Ease of use and clarity of interaction. |

---

## Ideal System Specifications

### Deliverables

The ideal system is expected to include:

- A fully integrated autonomous robot prototype.
- Navigation and perception software modules.
- Ability to move without QR codes by relying on a created digital map.

### Design Specifications

| Subsystem | Ideal Specification |
|---|---|
| Power System | 24 V battery with 8-10 hours runtime. |
| Navigation | Collision-free RRT* path planning. |
| Perception | Vision-based object detection and environment sensing. |
| Control | Event-driven finite state machine for real-time decisions. |
| Mobility | Differential drive capable of approximately 1 m/s. |
| Safety | Obstacle avoidance and low-power handling. |

### Testing Procedure Roadmap

The project roadmap moves from the ideal simulation into a reduced, practical prototype implementation:

1. Simulate ideal robot behavior in ELG 4912.
2. Reduce the finite state machine for Raspberry Pi execution.
3. Design and validate the custom power distribution PCB.
4. Implement the differential drive motor system.
5. Establish Raspberry Pi to ESP32 communication.
6. Develop an interactive user interface.
7. Acquire sensor data from camera and ultrasonic sensors.
8. Create and populate the digital map.
9. Apply RRT* pathfinding.
10. Integrate perception, navigation, and control.
11. Implement and tune the control system.
12. Validate performance through public testing.

### User Interaction

Users select a destination through a simple interface. The robot gives visual feedback and autonomously guides the user to the selected location. The interaction is designed to require no prior training and to support real-time system status updates.

---

## System Design, Simulation, and Modeling

A team composition change between semesters led to a redesign of the perception subsystem. The initial ESP32-CAM approach was replaced with a standard webcam and AI-based target detection, including human face detection and QR/ArUco-based table identification.

### Deliverables

This phase produced validated design artifacts, including:

- System architecture diagrams.
- Subsystem block diagrams.
- Mathematical models for motion, sensing, and control behavior.
- Occupancy grid maps.
- RRT* path planning outputs.
- Finite state machine validation scenarios.

Simulation outputs confirmed collision-free navigation and correct state transitions. Key indicators such as navigation feasibility, responsiveness, and estimated runtime were derived from simulations.

### System Architecture

The ideal system integrates power distribution, sensing, control, driving, and user-interface subsystems through a central controller.

![System connections of the ideal system](assets/ideal-system-connections.png)

### Ideal State Machine

The robot behavior is governed by a finite state machine (FSM). It manages transitions between states such as:

- `Idle`
- `StartUp`
- `PathFinding`
- `Navigate`
- `Obstructed`
- `Low Power`
- `Cancel`
- `Reached`

Transitions are triggered by obstacle detection, battery level, user commands, and destination status. This enables real-time decision-making and safe autonomous navigation.

![State machine of the ideal system](assets/ideal-state-machine.png)

### Motor Control System

The robot uses differential drive kinematics.

![Differential drive model](assets/differential-drive-model.png)

#### Inverse Kinematics

$$
\omega_R = \frac{1}{R}\left(v + \frac{\omega L}{2}\right)
$$

$$
\omega_L = \frac{1}{R}\left(v - \frac{\omega L}{2}\right)
$$

#### Forward Kinematics

$$
v = \frac{R}{2}(\omega_R + \omega_L)
$$

$$
\omega = \frac{R}{L}(\omega_R - \omega_L)
$$

Where:

| Symbol | Meaning | Unit |
|---|---|---|
| $\omega$ | Angular velocity | rad/s |
| $v$ | Linear velocity | m/s |
| $R$ | Wheel radius | m |
| $L$ | Wheelbase distance | m |
| $\theta$ | Heading angle | rad |

### MATLAB Differential Drive Simulation

The simulation starts with commanded linear velocity $v$ and angular velocity $\omega$, converts them into left and right wheel speeds, reconstructs the body velocity, and integrates motion over time.

![MATLAB differential drive model](assets/matlab-differential-drive-model.png)

The position update equations are:

$$
\dot{x} = v\cos\theta
$$

$$
\dot{y} = v\sin\theta
$$

$$
\dot{\theta} = \omega
$$

Because the position equations contain $\sin\theta$ and $\cos\theta$, the model is nonlinear. Therefore, it is not a linear time-invariant system, and a standard transfer function cannot be derived for the full robot motion without linearization.

#### Matrix Gain Representation

$$
\begin{bmatrix}
\omega_L \\
\omega_R
\end{bmatrix}
=
\begin{bmatrix}
\frac{1}{R} & -\frac{L}{2R} \\
\frac{1}{R} & \frac{L}{2R}
\end{bmatrix}
\begin{bmatrix}
v \\
\omega
\end{bmatrix}
$$

#### Simulation Results

**Control Input**

| Input | Value |
|---|---:|
| $v$ | 0.1 m/s |
| $\omega$ | 0.5 rad/s |

**Inverse Kinematics**

| Wheel Speed | Value |
|---|---:|
| $\omega_R$ | -0.25 rad/s |
| $\omega_L$ | 0.25 rad/s |

**Forward Kinematics**

| Body Speed | Value |
|---|---:|
| $v$ | 0.1 m/s |
| $\omega$ | 0.5 rad/s |

**Pose**

| Pose | Value |
|---|---:|
| $x$ | 0.1092 |
| $y$ | 0.0308 |
| $\theta$ | 0.575 rad |

The robot moved forward, drifted sideways along a curve, and rotated to approximately 0.575 rad.

---

## PCB Design and Hardware Integration

The custom PCB integrates power distribution and signal routing into one hardware platform.

A 12 V battery connects through the `BAT_IN` terminal and is distributed through a protection stage composed of fuse `F1` and diode `D1`, forming the `VBAT` rail. A DC-DC buck converter connects through `DCDC_IN` and `DCDC_OUT`, generating a regulated 5 V supply for the Raspberry Pi and low-voltage components.

### PCB Schematic

The schematic defines electrical connections for the integrated power system and signal routing between components.

![PCB schematic](assets/pcb-schematic.png)

The schematic highlights the main nets: `VBAT`, `5V`, and `GND`, and their connections to the ESP32, motor driver interface, and external modules.

### PCB Layout

The layout shows physical component placement and routing. High-current paths such as `VBAT` are routed with wider traces, especially between `BAT_IN`, the fuse, and motor driver connections. Low-power ESP32 signal lines are routed separately to reduce interference.

![PCB layout](assets/pcb-layout.png)

### ESP32 and Motor Control Integration

The ESP32 is mounted using header connectors and acts as the main motor-control unit. It generates PWM signals and interfaces with sensors. The PCB connects the ESP32 to the L298N motor driver through labeled connectors such as `L298_ESP1`, `Motor_A1`, and `Motor_B1`.

Motor power is supplied from `VBAT`, while control signals come from the ESP32. This keeps power and logic separated.

---

## ROS2 Architecture

The Jim-E control system is implemented as a ROS2 node using `rclpy`. The `HostRobotLogic` node coordinates perception, control, and communication.

Publishers and subscribers enable real-time data exchange between sensors, the user interface, and actuators. A periodic timer drives the FSM, while standard ROS2 message types keep subsystems modular.

> Docker was initially considered, but remote SSH into the Raspberry Pi with a basic web interface proved more efficient than creating a second ROS2 environment on a PC.

![ROS2 architecture](assets/ros2-architecture.png)

---

## Path Finding

Path planning is implemented using the RRT* algorithm to generate collision-free paths within an occupancy grid. The algorithm samples nodes, explores the environment, and optimizes paths toward the target.

![Python simulation of RRT*](assets/rrt-star-simulation.png)

---

## Prototype Definition, Performance, and Analysis

The final semester prototype focused on reaching the interactive-interface milestone due to budget and time limitations.

### Materials and Components

| Component | Specification | Purpose |
|---|---|---|
| Raspberry Pi 4 | Quad-core CPU, Linux OS, ROS2 Humble | Executes perception, RRT* path planning, and system logic. |
| USB Webcam | At least 640x480 at 30 FPS | Captures visual data for face detection and QR/ArUco recognition. |
| Mobile Device | Android / web interface | Allows the user to select a destination and interact with the robot. |
| ESP32 Microcontroller | 240 MHz, WiFi/Bluetooth | Generates PWM signals and processes encoder data for odometry. |
| L298N Motor Driver | Dual H-bridge | Drives the left and right DC motors. |
| JGA25-371 DC Motor | 170 RPM geared motor | Provides actuation and movement. |
| Wheel Encoder | Quadrature, 750 counts/rev | Measures wheel rotation for odometry. |
| Battery | 12 V LiFePO4 | Supplies energy to motors and system. |
| DC-DC Buck Converter | 24/12 V to 5 V, 5 A | Provides stable 5 V power for the Raspberry Pi and ESP32. |
| Wheels / Wheelbase | $R = 0.0325$ m, $L = 0.210$ m | Converts motor rotation to linear motion. |
| Chassis | Acrylic, PLA 3D printed | Robot body and structural support. |
| Wiring / Connections | 2.54 mm XH, JST-XH | Electrical connections. |

### Changes from the Ideal Design

Several modifications were made to address implementation challenges:

- The motor-control architecture was revised to strengthen Raspberry Pi to ESP32 communication.
- Ultrasonic sensing was added for real-time obstacle detection.
- The robot height and form factor were reduced to lower the center of mass and reduce motor torque requirements.
- The ESP32-CAM approach was replaced with a webcam and AI-based detection pipeline.

### Prototype Top Level

![Top level of the prototype](assets/prototype-top-level.png)

### Prototype State Machine

![State machine of the prototype](assets/prototype-state-machine.png)

The prototype FSM uses the following states:

| State | Description |
|---|---|
| `CLIENT_CHECK` | Robot scans the environment for a user. |
| `CLIENT_ALIGN` | Robot aligns orientation with the detected user. |
| `CLIENT_MOVE` | Robot moves toward the user. |
| `OPTION_SELECT_CLIENT` | User selects service/destination. |
| `TABLE_CHECK` / `TABLE_ALIGN` / `TABLE_MOVE` | Robot navigates toward the table using QR/ArUco detection. |
| `OPTION_SELECT_TABLE` | User interaction for robot retreat. |
| `HOME_CHECK` / `HOME_ALIGN` / `HOME_MOVE` | Robot returns to base. |

---

## Altered Testing Procedures

### PCB Performance Testing

The custom PCB was validated through electrical and functional tests.

#### ERC and DRC Validation

KiCad Electrical Rule Check (ERC) and Design Rule Check (DRC) tools were used to verify the schematic and layout. ERC confirmed schematic connectivity, while DRC checked manufacturing constraints such as trace clearance and routing rules. After resolving initial warnings, no critical errors remained.

#### Power Distribution Testing

A bench power supply was used to simulate the 12 V battery input. The following checks were completed:

- Voltage verification at `VBAT` after fuse `F1` and diode `D1`.
- Measurement of regulated 5 V output from the buck converter.
- Continuity testing to ensure no short circuits.

The tests confirmed stable voltage levels and proper protection/regulation behavior.

#### Connectivity and Signal Verification

Connections between the ESP32, motor driver interface, and external modules were verified:

- GPIO continuity was tested between ESP32 headers and output connectors.
- Signal paths to the L298N interface were confirmed.
- No unintended disconnections or short circuits were detected.

#### Post-Soldering Testing

- Verified overall PCB functionality and power distribution.
- Identified fuse failure due to incorrect diode selection.
- Detected wiring inconsistencies and corrected connections.
- Confirmed stable 5 V supply across power rails.
- Performed short-circuit detection for electrical safety.
- Used LED indicators to validate power continuity.

### PWM Testing and Implementation

**Goal:** Determine the effective PWM operating range.

**Method:**

- PWM duty cycle varied from 0 to 255.
- Motor response observed visually and through encoder counts.

**Results:**

- No motion occurred below the motor's minimum threshold PWM value.
- Above the threshold, encoder counts increased proportionally with PWM.

The dead zone is caused by static friction torque, back-EMF effects, and voltage drops in the L298N driver. The control algorithm must enforce:

```text
PWM >= PWMmin
```

### Encoder Resolution Determination

The wheel was manually rotated or driven through controlled motor input. Encoder counts were recorded over one full revolution.

Measured result:

```text
N = 750 pulses/rev
```

Multiple trials showed variation within an acceptable error margin of less than 5%.

### Distance Conversion

Wheel circumference:

$$
C = \pi D
$$

Distance per encoder pulse:

$$
d_{pulse} = \frac{\pi D}{750}
$$

This value converts encoder counts into linear displacement.

### 90-Degree Turn Calibration

For a 90-degree turn:

$$
\Delta\theta = 90^\circ = \frac{\pi}{2}
$$

$$
\Delta\theta = \frac{\Delta R - \Delta L}{b}
$$

For the ideal case, $\Delta R = -\Delta L$:

$$
\Delta\theta = \frac{2\Delta R}{b}
$$

$$
\Delta R = \frac{b\Delta\theta}{2} = \frac{b\pi}{4}
$$

Encoder counts:

$$
counts = \frac{\Delta R}{d_{pulse}}
$$

| Result | Counts |
|---|---:|
| Theoretical | ~575 |
| Measured | ~510 |

Main error sources include wheel slip, surface irregularities, and non-ideal rotation center.

---

## Validation from Midterm Test Cases

| Requirement / Test | Result |
|---|---|
| Trigger emergency button and verify motors cut power immediately. | Success |
| Verify HC-SR04 sensors trigger a motor-direction change when an obstacle is detected. | Future work |
| Calibrate ESP32 PWM and measure physical travel speed near 1 m/s target. | Error: minimum PWM was too high; trade-off for pricing. |
| Confirm only necessary functions are active and non-essential features are removed from launch file. | Success |
| Disconnect USB-C between Raspberry Pi and ESP32 during movement and verify motors stop within 500 ms. | Success |
| Isolate a person in a live stream. | Success |
| Select the nearest person. | Error: more than 1 s latency and high minimum speed made lock-in difficult. |
| Recognize a target ArUco pattern and choose the nearest marker. | Success |
| Recognize thumbs-up gesture. | Ignored: irrelevant to final requirement. |
| Use ROS2 to allow next `SEARCH(Target)` step. | Ignored: converted to user interaction. |
| SSH into Raspberry Pi from macOS over local network. | Success |
| Use ESP32 RGB/LED state indicator. | Success: forward state represented using ESP32 LED 2. |
| Confirm common ground between Raspberry Pi, ESP32, and L298N. | Success |
| Verify L298N motor driver power and Raspberry Pi voltage stability. | Success: same source, but buck converter keeps logic supply independent. |
| Verify webcam stream meets 640x480 at 30 FPS. | Success |
| Verify HC-SR04 echo voltage divider steps 5 V down to safe ESP32 3.3 V input. | Future work |
| Confirm UART baud rate at 115200 in Python and ESP32 firmware. | Success |

---

## Division of Responsibility

| Team Member | Responsibility |
|---|---|
| Marie Annaëlle Alison Emilien | Logical operation and user interface. |
| Mykhailo Selivanov | Motor system and assembly. |
| Fatoumata Tatcher Traore | Power distribution PCB and electrical connections. |

---

## Business Case

Jim-E presents a scalable solution to improve efficiency and customer experience in hospitality environments. The business model focuses on reducing repetitive service tasks while improving consistency and interaction quality.

### Value Proposition

- Automates guest guidance and indoor navigation.
- Reduces staff workload.
- Improves operational efficiency.
- Enhances customer experience through consistent, technology-driven interaction.

### Customer Segments

- Restaurants.
- Cafés.
- Hotels.
- Event venues.
- Guests who benefit from improved service and interaction.

### Channels

- Direct sales and online platforms.
- Live demonstrations and hospitality showcases.
- Social media and technology-based marketing.

### Customer Relationships

- Onboarding and setup support.
- Customization based on business needs.
- Ongoing maintenance and technical support.
- Feedback-driven improvements.

### Revenue Streams

- Direct hardware sales.
- Leasing or subscription-based models.
- Maintenance services.
- Software upgrade services.

### Key Activities

- System design and engineering.
- Software development and integration.
- Hardware assembly and testing.
- Deployment and customer support.

### Key Resources

- Engineering and development expertise.
- ROS2 and vision-model software frameworks.
- Hardware components and prototyping tools.

### Key Partnerships

- Hardware suppliers and manufacturers.
- Development and research collaborators.
- Potential industry partners for deployment.

### Cost Structure

- Hardware components and manufacturing.
- Development and integration costs.
- Maintenance and support services.
- Marketing and deployment expenses.

---

## Social, Environmental, Legal, and Ethical Impact

### Social Impact

- Improves service efficiency.
- Reduces repetitive staff workload.
- Enhances customer experience through consistent interaction.
- May shift job roles toward higher-value tasks rather than eliminating them.

### Environmental Impact

- Battery-powered system produces low direct emissions.
- Embedded hardware keeps energy consumption moderate.
- Energy-efficient components and power management can further reduce impact.

### Economic Impact

- Can reduce operational costs over time.
- Requires initial investment for deployment.
- Supports automation trends in the service industry.

### Legal and Ethical Considerations

- Must ensure safe public operation through collision avoidance and emergency stop functionality.
- Must address privacy concerns related to vision-based perception and face detection.
- Must comply with local safety and data-handling regulations.

---

## Professionalism

The project demonstrates:

- Application of engineering principles for safe and reliable system design.
- Consideration of public safety through obstacle avoidance and controlled motion.
- Clear division of team responsibilities based on expertise.
- Ethical awareness in deployment, especially user interaction and data privacy.
- Use of standard engineering tools and methods, including simulation, modeling, and testing.

---

## Conclusion

This project demonstrates the transition from a simulation-based design in ELG 4912 to a functional prototype in ELG 4913. Core functionalities, including navigation, control logic, mechanical assembly, custom PCB power distribution, and user interaction, were implemented and validated in controlled environments.

Performance limitations remain, especially in vision processing, system latency, and robustness. Despite these challenges, Jim-E confirms the feasibility of a low-cost autonomous hosting robot and establishes a strong foundation for future development.

---

## Future Work

### Motor System Imbalance

- Characterize asymmetry in wheel performance compared with datasheet specifications.
- Investigate motor constants, driver behavior, and loading conditions.
- Add encoder-based calibration and closed-loop PID speed control.
- Verify or replace hardware where needed.

### System Latency Greater Than 1 Second

- Profile the perception-to-actuation pipeline.
- Optimize CPU-bound vision processing.
- Reduce ROS2 communication overhead.
- Improve control-loop timing.
- Evaluate hardware acceleration using a GPU or NPU.

### Kalman Filter-Based Sensor Fusion

- Implement an Extended Kalman Filter (EKF) for state estimation: $[x, y, \theta, v]$.
- Fuse odometry and vision-based measurements.
- Reduce noise and drift.
- Improve localization accuracy and control stability.

### Data Collection for Digital Mapping

- Systematically collect environmental data for occupancy-grid generation.
- Integrate vision and odometry for consistent map representation.
- Move toward SLAM-based mapping and localization.

### Post-Sensor Data Processing

- Improve the perception pipeline beyond raw data acquisition.
- Add filtering, feature extraction, and decision-layer integration.
- Improve detection robustness and state transitions.

### Autonomous Charging Station

- Design a docking and alignment strategy using vision-based markers such as ArUco.
- Integrate automatic recharge with the power-management system.
- Enable extended operation without manual intervention.

### Dashboard Testing

- Add robust dashboard testing and validation.
- Improve file I/O handling.
- Add controlled logging and safeguards against unexpected shutdowns.
- Introduce version control, periodic data backups, and error-handling routines.

---

## Appendices

### Appendix A - Patent Application Concept

**Proposed invention:** An autonomous hosting robot integrating vision-based navigation, user interaction, and event-driven control for indoor environments.

**Novelty:** A low-cost architecture combining embedded systems with vision-based navigation. The ideal future version may include custom embedded systems.

**Key Components:**

- Perception subsystem: camera-based detection.
- Navigation subsystem: occupancy grid and RRT* path planning.
- Control subsystem: finite state machine.
- Power subsystem: battery management with low-power handling.

**High-Level Claims:**

- Autonomous navigation using vision-only sensing in structured indoor environments.
- Event-driven control for real-time decision-making.
- Integration of user interaction with navigation and perception.

**Potential Applications:**

- Hospitality.
- Restaurants.
- Hotels.
- Event management.
- Indoor service robotics.

### Appendix B - PCB Design

![PCB 3D view](assets/pcb-3d-view.png)

![Fabricated PCB with assembled components and connectors](assets/fabricated-pcb.png)

![Design Rules Checker and Electrical Rules Checker validation](assets/erc-drc-validation.png)

### Appendix C - SolidWorks Base

![SolidWorks 3D assembly](assets/solidworks-3d-assembly.png)

![SolidWorks assembly drawing](assets/solidworks-assembly-drawing.png)

### Appendix D - ROS2 Architecture and Code Structure

The system uses a node-based architecture where communication is handled through publishers and subscribers. The `HostRobotLogic` node interacts with external components through the following topics.

#### Subscribed Topics

| Topic | Message Type | Purpose |
|---|---|---|
| `/image_raw` | `sensor_msgs/Image` | Raw camera input. |
| `/ultrasonic_distance` | `std_msgs/Float32` | Obstacle detection. |
| `/ui_interaction` | `std_msgs/String` | User confirmation input. |

#### Published Topics

| Topic | Message Type | Purpose |
|---|---|---|
| `/robot_cmd` | `std_msgs/String` | Motion commands to ESP32. |
| `/robot_current_state` | `std_msgs/String` | FSM state output. |
| `/robot_status` | `std_msgs/String` | System diagnostics. |
| `/robot_face` | `std_msgs/String` | UI/face display control. |
| `/camera_processed_image` | `sensor_msgs/Image` | Annotated video stream. |

#### Perception Pipeline

The perception module processes incoming image data using OpenCV and MediaPipe. Human detection is performed using MediaPipe face detection, while ArUco markers are used for table and home localization. Detection outputs include positional offsets and relative size estimates for alignment and distance approximation.

#### FSM Implementation

The FSM is divided into three operational phases:

1. Client interaction: detection, alignment, approach, and confirmation.
2. Table navigation: marker detection, alignment, and movement.
3. Return home: localization and docking sequence.

State transitions are triggered by sensor inputs, detection flags, and user interaction signals.

#### Control and Communication

Motion control uses high-level command publishing to `/robot_cmd`:

- `FORWARD`
- `LEFT`
- `RIGHT`
- `STOP`

The ESP32 motor controller interprets these commands. A ROS2 timer running every 0.1 s executes the main control loop.

#### System Monitoring and Debugging

The `/robot_status` topic provides real-time diagnostics, including current state and obstacle detection. ROS2 logging tracks state transitions and assists during debugging.

#### Limitations

The current implementation combines multiple functions in one node. This simplifies development but limits scalability. Future versions should separate perception, control, and interface nodes and add sensor fusion.

### Appendix E - ROS2 System Operation and Troubleshooting

#### System Initialization

```bash
cd ~/ros2_ws
rm -rf build/ install/ log/
colcon build --packages-select jime_core
source /opt/ros/humble/setup.bash
source install/setup.bash
ros2 launch jime_core jime_launch.py
```

#### System Monitoring

```bash
ros2 topic echo /robot_current_state
ros2 topic echo /robot_status
ros2 topic echo /ultrasonic_distance
ros2 topic info /robot_cmd
```

#### Communication and Control Commands

Commands sent from the Raspberry Pi to the ESP32 control robot motion:

| Command | Meaning |
|---|---|
| `FORWARD` | Move forward. |
| `LEFT` | Rotate right. |
| `RIGHT` | Rotate left. |
| `STOP` | Stop all motion. |

Example command:

```bash
ros2 topic pub --once /robot_cmd std_msgs/msg/String "{data: 'STOP'}"
```

### Appendix F - User Interface

**Interface:** <https://alison0704.github.io/Capstone-JimE-Interface/>

![Face interface](assets/face-interface.png)

![Dashboard interface](assets/dashboard-interface.png)

---

## Glossary

| Term | Definition |
|---|---|
| Autonomous Navigation | A robot's ability to move through an environment without human intervention using sensing and decision-making algorithms. |
| Occupancy Grid | A map representation where the environment is divided into cells classified as free space or obstacles. |
| RRT* | Rapidly Exploring Random Tree Star, a sampling-based path planning algorithm that finds collision-free paths and iteratively improves them. |
| SLAM | Simultaneous Localization and Mapping, a technique for building a map while estimating robot position. |
| FSM | Finite State Machine, a control model based on states and transitions. |
| Perception Subsystem | The part of the system that acquires and interprets environmental data. |
| Computer Vision | A field focused on enabling machines to interpret visual information. |
| QR Code | A two-dimensional barcode used to encode information such as table identifiers. |
| Differential Drive | A locomotion system where two independently driven wheels control linear and rotational motion. |
| Odometry | Estimating robot position and orientation using motion data such as wheel encoder counts. |
| Latency | The delay between input and system response. |
| Embedded System | A dedicated computing system inside a larger system, often with limited resources. |
| ROS2 | Robot Operating System 2, middleware used to develop robotic systems. |
| State of Charge | Remaining battery capacity as a percentage of total capacity. |
| Obstacle Avoidance | Detecting and navigating around obstacles. |

---

## Bibliography

1. KiCad, "KiCad Documentation." <https://docs.kicad.org/>
2. Open Robotics, "Understanding ROS 2 Nodes," ROS 2 Documentation. <https://docs.ros.org/en/foxy/Tutorials/Beginner-CLI-Tools/Understanding-ROS2-Nodes/Understanding-ROS2-Nodes.html>
3. STMicroelectronics, *L298N Dual H-Bridge Motor Driver Datasheet*.
4. MathWorks, "Simulink and MATLAB Documentation." <https://www.mathworks.com/help>
5. ThingSpeak, "IoT Analytics Platform Documentation." <https://thingspeak.com/>
6. Espressif Systems, "ESP32 LED PWM Controller Documentation." <https://docs.espressif.com/projects/esp-idf/en/latest/esp32/api-reference/peripherals/ledc.html>
7. S. Karaman and E. Frazzoli, "Sampling-based algorithms for optimal motion planning," *The International Journal of Robotics Research*, vol. 30, no. 7, pp. 846-894, 2011.
8. ROS 2 Documentation, "ROS 2 Documentation: Humble Hawksbill." <https://docs.ros.org/en/humble/>
9. OpenCV, "Open Source Computer Vision Library." <https://opencv.org/>
10. Google, "MediaPipe Solutions." <https://developers.google.com/mediapipe>
11. S. Garrido-Jurado, R. Muñoz-Salinas, F. J. Madrid-Cuevas, and M. J. Marín-Jiménez, "Automatic generation and detection of highly reliable fiducial markers under occlusion," *Pattern Recognition*, vol. 47, no. 6, pp. 2280-2292, 2014.
12. Raspberry Pi Documentation, "Raspberry Pi 4 Model B Documentation." <https://www.raspberrypi.com/documentation/computers/raspberry-pi.html>
13. Espressif Systems, "ESP32 Series Datasheet." <https://www.espressif.com/>
14. STMicroelectronics, "L298 Dual Full-Bridge Driver Datasheet." <https://www.st.com/>
15. G. Dudek and M. Jenkin, *Computational Principles of Mobile Robotics*, 2nd ed. Cambridge, U.K.: Cambridge University Press, 2010.
16. H. Durrant-Whyte and T. Bailey, "Simultaneous localization and mapping: Part I," *IEEE Robotics & Automation Magazine*, vol. 13, no. 2, pp. 99-110, 2006.
17. Open Robotics, "ROS 2 Design Documentation." <https://design.ros2.org/>
18. R. Siegwart, I. R. Nourbakhsh, and D. Scaramuzza, *Introduction to Autonomous Mobile Robots*, 2nd ed. Cambridge, MA, USA: MIT Press, 2011.
19. A. Elfes, "Occupancy grids: A stochastic spatial representation for active robot perception," in *Proceedings of the IEEE International Conference on Robotics and Automation*, 1989, pp. 941-946.
20. Battery University, "Lithium Iron Phosphate Battery Guide." <https://batteryuniversity.com/>

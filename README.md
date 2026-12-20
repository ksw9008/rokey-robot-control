# rokey_robot_control

ROS2 기반 로봇 제어 패키지 (3인 협업 실습 프로젝트)

## 프로젝트 소개
`rokey_robot_control`은 이동 로봇의 `/cmd_vel` 속도 명령을 안전하게 제한하고,
필요 시 긴급 정지할 수 있는 간단한 ROS2 Python 패키지입니다.

## 주요 기능
- 속도 제한 노드 (`velocity_limiter`): 최대 선속도/각속도를 넘지 않도록 제한
- 긴급 정지 노드 (`emergency_stop`): 정지 명령 토픽 수신 시 0 속도 publish
- launch 파일로 한 번에 실행
- YAML 파라미터로 속도 제한 값 설정

## 패키지 구조
```text
rokey_robot_control/
├── rokey_robot_control/
│   ├── velocity_limiter.py
│   └── emergency_stop.py
├── launch/robot_control.launch.py
├── config/params.yaml
├── package.xml
├── setup.py
└── setup.cfg
```

## 실행 방법 (ROS2 Humble 기준 예시)
```bash
# 워크스페이스에서
colcon build --packages-select rokey_robot_control
source install/setup.bash
ros2 launch rokey_robot_control robot_control.launch.py
```

## 파라미터
- `max_linear` (float): 최대 선속도 (m/s), 기본 0.22
- `max_angular` (float): 최대 각속도 (rad/s), 기본 2.84

## 팀원 역할
- A: 문서/통합
- B: 제어 로직 노드
- C: launch/파라미터/설정

## 라이선스
Apache-2.0 (학습용)

## 노드 / 토픽

### velocity_limiter
- 구독: `/cmd_vel_in` (geometry_msgs/Twist)
- 발행: `/cmd_vel` (geometry_msgs/Twist)
- 파라미터: `max_linear`, `max_angular`

### emergency_stop
- 구독: `/emergency_stop` (std_msgs/Bool)
- 발행: `/cmd_vel` (geometry_msgs/Twist, 0 속도)
- 파라미터: `stop_timeout_sec`

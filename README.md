# home-UDH1-bringup

> [!IMPORTANT]
> Antes de clonar ou utilizar este repositório, leia obrigatoriamente o repositório [`home-UDH1-guide`](ttps://github.com/UnipDroidians-Robotics-Team/home-UDH1-guide.git).
>
> O guia contém a estrutura correta do workspace, a configuração do ambiente e as instruções necessárias para trabalhar com a plataforma UDH1.
>
> **Não clone este repositório antes de concluir as instruções apresentadas no guia.**

## Descrição

Este repositório contém o pacote ROS 2 responsável pela inicialização dos principais sistemas da plataforma robótica UDH1.

O pacote reúne launch files para:

- navegação autônoma;
- mapeamento;
- teleoperação;
- visualização no RViz;
- simulação no Gazebo.

Este é um repositório privado destinado ao uso interno da equipe UnipDroidians.

## Estrutura do repositório

```text
home-UDH1-bringup/
├── launch/
│   ├── gazebo.launch.py
│   ├── navigation.launch.py
│   ├── udh1_mapping.launch.py
│   └── udh1_teleop.launch.py
├── resource/
│   └── udh1_bringup
├── rviz/
│   └── nav2_udh1.rviz
├── test/
├── udh1_bringup/
│   └── __init__.py
├── .gitignore
├── LICENSE
├── package.xml
├── setup.cfg
├── setup.py
└── README.md
```

O nome interno do pacote ROS 2 permanece:

```text
udh1_bringup
```

## Launch files

| Arquivo                  | Função                                                       |
| ------------------------ | ------------------------------------------------------------ |
| `navigation.launch.py`   | Inicializa os componentes utilizados na navegação autônoma.  |
| `udh1_mapping.launch.py` | Inicializa o mapeamento com o SLAM Toolbox.                  |
| `udh1_teleop.launch.py`  | Inicializa os componentes utilizados durante a teleoperação. |
| `gazebo.launch.py`       | Inicializa a simulação do UDH1 no Gazebo.                    |

## Requisitos

O ambiente deve estar preparado conforme o `home-UDH1-guide`.

Principais dependências:

- Ubuntu 22.04;
- ROS 2 Humble;
- Python 3.10;
- Navigation2;
- SLAM Toolbox;
- RViz 2;
- Gazebo;
- `sllidar_ros2`;
- demais pacotes do UDH1.

## Clonagem

> [!WARNING]
> Antes de executar o clone, confirme que as instruções do `home-UDH1-guide` foram concluídas.

```bash
cd ~/UnipDroidian/Home/UDH1/src
git clone https://github.com/UnipDroidians-Robotics-Team/home-UDH1-bringup.git
```

## Compilação

Na raiz do workspace:

```bash
cd ~/UnipDroidian/Home/UDH1
colcon build --packages-select udh1_bringup --symlink-install
source install/setup.bash
```

## Execução

### Navegação

```bash
ros2 launch udh1_bringup navigation.launch.py
```

### Mapeamento

```bash
ros2 launch udh1_bringup udh1_mapping.launch.py
```

### Teleoperação

```bash
ros2 launch udh1_bringup udh1_teleop.launch.py
```

### Simulação

```bash
ros2 launch udh1_bringup gazebo.launch.py
```

## Observações

- Os mapas e configurações de navegação pertencem ao repositório `home-UDH1-navigation`.
- O launch de teleoperação pode depender da execução separada do nó de controle manual.
- Os caminhos e dependências serão revisados após a análise dos demais repositórios do UDH1.

## Contribuição

As alterações devem seguir o fluxo de branches, commits e Pull Requests definido no `CONTRIBUTING.md` da organização.

Não faça alterações diretamente na branch `main`.

## Repositórios relacionados

- [`home-UDH1-guide`](https://github.com/UnipDroidians-Robotics-Team/home-UDH1-guide.git)
- [`home-UDH1-firmware`](https://github.com/UnipDroidians-Robotics-Team/home-UDH1-firmware.git)
- [`home-UDH1-navigation`](https://github.com/UnipDroidians-Robotics-Team/home-UDH1-navigation.git)
- [`home-UDH1-teleop`](https://github.com/UnipDroidians-Robotics-Team/home-UDH1-teleop.git)
- [`home-UDH1-description`](https://github.com/UnipDroidians-Robotics-Team/home-UDH1-description.git)

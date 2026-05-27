COURSE = [
    {
        'id': 'base',
        'title': '1. Base: eletrônica, lógica e segurança',
        'goal': 'Entender corrente, tensão, resistência, protoboard, multímetro e alimentação sem queimar componentes.',
        'topics': ['Lei de Ohm', '5V, 3.3V e 12V', 'GND comum', 'resistores', 'LED', 'botões', 'protoboard', 'multímetro', 'polaridade', 'fusíveis'],
        'projects': ['Acender LED com resistor', 'Botão liga/desliga', 'Medir tensão de fonte USB', 'Testar continuidade com multímetro'],
        'warning': 'Nunca comece mexendo com tomada 110/220V. Robótica se aprende primeiro com baixa tensão.'
    },
    {
        'id': 'microcontroladores',
        'title': '2. Microcontroladores: Arduino, ESP32 e Raspberry Pi Pico',
        'goal': 'Aprender o cérebro dos dispositivos: ler sensores, acionar atuadores e se comunicar por Wi‑Fi/Bluetooth.',
        'topics': ['Arduino IDE', 'MicroPython', 'ESP-IDF/Arduino Core', 'GPIO', 'PWM', 'ADC', 'I2C', 'SPI', 'UART'],
        'projects': ['Sensor de presença com ESP32', 'Controle de LED por página web', 'Leitura de temperatura', 'Display OLED com I2C'],
        'warning': 'ESP32 usa lógica 3.3V. Alguns sensores 5V precisam conversor de nível lógico.'
    },
    {
        'id': 'mecanica',
        'title': '3. Mecânica: movimento, motores e estrutura',
        'goal': 'Transformar eletrônica em movimento físico: rodas, engrenagens, braços, suportes e caixas.',
        'topics': ['servo motor', 'motor DC', 'motor de passo', 'driver L298N/TB6612/A4988', 'torque', 'engrenagens', 'chassi', 'rolamentos'],
        'projects': ['Carrinho desviador de obstáculos', 'Braço servo simples', 'Porta automática em miniatura', 'Mini esteira controlada'],
        'warning': 'Motor não deve ser alimentado direto pelo pino do microcontrolador. Use driver e fonte separada quando necessário.'
    },
    {
        'id': 'sensores',
        'title': '4. Sensores: visão, distância e ambiente',
        'goal': 'Dar percepção aos robôs e à casa: presença, luminosidade, temperatura, gás, porta aberta e câmera.',
        'topics': ['HC-SR04', 'PIR', 'DHT22', 'BME280', 'LDR', 'reed switch', 'sensor de gás', 'câmera', 'RFID/NFC', 'balança HX711'],
        'projects': ['Alarme de porta', 'Medidor de temperatura', 'Sensor de caixa d’água', 'Contador de pessoas com câmera'],
        'warning': 'Sensores baratos variam bastante. Sempre calibre e teste antes de automatizar algo importante.'
    },
    {
        'id': 'iot',
        'title': '5. IoT e rede: dispositivos conversando',
        'goal': 'Conectar módulos pela rede usando MQTT, API HTTP, WebSocket e dashboards.',
        'topics': ['Wi‑Fi', 'MQTT', 'Mosquitto', 'JSON', 'API Flask', 'WebSocket', 'ESPHome', 'Node-RED'],
        'projects': ['ESP32 enviando temperatura por MQTT', 'Dashboard Flask', 'Botão físico acionando evento no servidor', 'Automação por horário'],
        'warning': 'Evite depender só da internet. Uma casa autônoma deve funcionar localmente mesmo sem nuvem.'
    },
    {
        'id': 'home_assistant',
        'title': '6. Casa autônoma: Home Assistant + Flask + ESP32',
        'goal': 'Criar a central da casa: sensores, regras, câmeras, energia, notificações e comandos locais.',
        'topics': ['Home Assistant', 'ESPHome', 'MQTT', 'Zigbee', 'Matter', 'RF/IR', 'dashboards', 'backups', 'permissões'],
        'projects': ['Luz automática por presença', 'Alarme simples', 'Irrigação inteligente', 'Monitor de energia', 'Controle de portão com segurança'],
        'warning': 'Fechaduras, portões e tomadas exigem redundância e segurança. Falha de software não pode trancar você fora de casa.'
    },
    {
        'id': 'impressao3d',
        'title': '7. Impressão 3D: criar peças para seus dispositivos',
        'goal': 'Projetar caixas, suportes, engrenagens, adaptadores e protótipos para robótica.',
        'topics': ['modelagem CAD', 'tolerância', 'PLA/PETG/ABS', 'slicer', 'suportes', 'infill', 'orientação', 'parafusos inserts'],
        'projects': ['Caixa para ESP32', 'Suporte de sensor PIR', 'Engrenagem simples', 'Case para dashboard', 'Braço servo impresso'],
        'warning': 'PLA é fácil para começar, mas PETG costuma resistir melhor a calor e peças funcionais.'
    },
    {
        'id': 'ia',
        'title': '8. IA e visão computacional',
        'goal': 'Usar câmera e modelos de IA para detectar pessoas, objetos, portas abertas e situações da casa.',
        'topics': ['OpenCV', 'YOLO', 'detecção de movimento', 'reconhecimento local', 'privacidade', 'edge AI', 'logs de eventos'],
        'projects': ['Câmera que detecta movimento', 'Contador de pessoas', 'Detector de objeto na bancada', 'Assistente local para comandos'],
        'warning': 'Evite enviar imagens privadas para nuvem sem necessidade. Prefira processamento local quando possível.'
    }
]

SHOPPING = [
    {'phase': 'Começo barato', 'items': ['Kit Arduino Uno ou compatível', 'protoboard', 'jumpers macho/macho e macho/fêmea', 'LEDs', 'resistores variados', 'botões', 'potenciômetro', 'multímetro digital', 'fonte 5V USB boa'], 'priority': 'Comprar primeiro'},
    {'phase': 'IoT/casa', 'items': ['ESP32 DevKit', 'Raspberry Pi Pico W', 'sensores DHT22/BME280', 'PIR', 'reed switch magnético', 'relé 5V com optoacoplador', 'módulo MOSFET', 'fonte 5V/12V', 'cabos e caixa plástica'], 'priority': 'Comprar depois dos testes básicos'},
    {'phase': 'Robôs móveis', 'items': ['chassi 2 rodas', 'motores DC com caixa de redução', 'driver TB6612FNG ou L298N', 'rodízio', 'sensor ultrassônico', 'bateria 18650 com suporte e carregador adequado'], 'priority': 'Comprar para projetos de movimento'},
    {'phase': 'Mecânica avançada', 'items': ['servos SG90/MG996R', 'motores de passo NEMA 17', 'drivers A4988/DRV8825', 'rolamentos', 'parafusos M3/M4', 'porcas insert para impressão 3D'], 'priority': 'Comprar quando começar braço/portas/engrenagens'},
    {'phase': 'Casa autônoma segura', 'items': ['Mini PC/Raspberry Pi para Home Assistant', 'dongle Zigbee/Matter se desejar', 'nobreak pequeno', 'roteador estável', 'sensores certificados', 'disjuntores/proteções instalados por profissional'], 'priority': 'Comprar antes de automatizar a casa real'},
    {'phase': 'Impressão 3D', 'items': ['Impressora 3D FDM confiável', 'filamento PLA para começar', 'PETG para peças funcionais', 'paquímetro digital', 'espátula', 'bicos reserva', 'mesa limpa', 'desumidificador/caixa seca para filamento'], 'priority': 'Comprar quando já souber que peças quer criar'}
]

ARCHITECTURE = [
    {'layer': 'Camada física', 'desc': 'Sensores, motores, lâmpadas, fechaduras, bombas, câmeras e estruturas impressas em 3D.'},
    {'layer': 'Controle local', 'desc': 'ESP32/Arduino/Pico lendo sensores e acionando atuadores em baixa tensão.'},
    {'layer': 'Comunicação', 'desc': 'MQTT, HTTP, ESPHome, Wi‑Fi, Zigbee/Matter, RF/IR quando fizer sentido.'},
    {'layer': 'Servidor da casa', 'desc': 'Home Assistant para automações estáveis e Flask para seus painéis, cursos, logs e regras personalizadas.'},
    {'layer': 'Banco de dados/logs', 'desc': 'SQLite/PostgreSQL para histórico de temperatura, presença, energia, alertas, manutenção e auditoria.'},
    {'layer': 'IA local', 'desc': 'OpenCV/modelos locais para visão, comandos por voz, análise de eventos e sugestões.'},
    {'layer': 'Interface', 'desc': 'Dashboard web responsivo para PC/celular, com permissões, botões manuais e status em tempo real.'},
    {'layer': 'Segurança', 'desc': 'Fallback manual, fusíveis, proteção elétrica, backups, autenticação, logs e botão físico de emergência.'}
]

PROJECTS = [
    {'title': 'LED inteligente local', 'level': 'Iniciante', 'parts': 'ESP32, LED, resistor, protoboard', 'objective': 'Ligar/desligar pelo navegador e entender GPIO.'},
    {'title': 'Sensor de presença no corredor', 'level': 'Iniciante', 'parts': 'ESP32, PIR, LED/buzzer', 'objective': 'Detectar movimento e registrar evento.'},
    {'title': 'Monitor de temperatura e umidade', 'level': 'Iniciante', 'parts': 'ESP32, DHT22/BME280, display OLED opcional', 'objective': 'Criar dashboard ambiental.'},
    {'title': 'Irrigação automática', 'level': 'Intermediário', 'parts': 'ESP32, sensor umidade solo, relé/MOSFET, bomba 12V', 'objective': 'Controlar bomba por regra e horário.'},
    {'title': 'Fechamento de janela/porta em protótipo', 'level': 'Intermediário', 'parts': 'Servo/motor de passo, sensor fim de curso, fonte externa', 'objective': 'Aprender movimento com segurança e limite físico.'},
    {'title': 'Carrinho robô desviador', 'level': 'Intermediário', 'parts': 'Chassi, motores DC, driver, HC-SR04, bateria', 'objective': 'Aprender navegação simples.'},
    {'title': 'Central Flask da casa', 'level': 'Intermediário', 'parts': 'PC/Raspberry Pi, Flask, SQLite, MQTT', 'objective': 'Registrar dispositivos, logs e comandos manuais.'},
    {'title': 'Casa com Home Assistant + ESPHome', 'level': 'Avançado', 'parts': 'Servidor local, ESP32, sensores, MQTT/ESPHome', 'objective': 'Automação estável, local e expansível.'},
    {'title': 'Câmera com detecção local', 'level': 'Avançado', 'parts': 'Webcam/IP cam, PC local, OpenCV', 'objective': 'Detectar presença/objetos sem depender da nuvem.'}
]

PRINTERS = [
    {'name': 'Bambu Lab A1 Mini/A1', 'why': 'Boa para começar com menos ajuste manual; útil para prototipagem rápida.', 'attention': 'Comprar somente em canal confiável e verificar revisões/lotes por segurança.'},
    {'name': 'Creality Ender-3 V3 SE/KE', 'why': 'Mais acessível e popular, boa para aprender manutenção e ajustes.', 'attention': 'Pode exigir mais calibração e paciência que modelos mais automáticos.'},
    {'name': 'Prusa / modelos CoreXY', 'why': 'Linha com boa documentação e foco em confiabilidade.', 'attention': 'Custo costuma ser maior; avalie orçamento e disponibilidade no Brasil.'}
]

SAFETY_RULES = [
    'Teste tudo primeiro em bancada com baixa tensão.',
    'Use fonte dimensionada; motor puxa pico de corrente.',
    'Separe alimentação de motores e lógica quando necessário, mas mantenha GND comum quando o circuito exigir.',
    'Nunca acione tomada 110/220V sem caixa, isolamento, fusível/disjuntor e conhecimento elétrico.',
    'Relé barato não torna um projeto seguro automaticamente.',
    'Toda automação crítica precisa de modo manual e desligamento de emergência.',
    'Registre o que foi alterado: data, peça, código, firmware, alimentação e comportamento.',
    'Não automatize fechadura/portão sem fallback físico.'
]

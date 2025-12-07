CREATE DATABASE IF NOT EXISTS sghss_vida_plus
  DEFAULT CHARACTER SET utf8mb4
  COLLATE utf8mb4_unicode_ci;

USE sghss_vida_plus;

CREATE TABLE unidades (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(120) NOT NULL,
    endereco VARCHAR(200),
    criado_em DATETIME DEFAULT CURRENT_TIMESTAMP
);

INSERT INTO unidades (nome, endereco)
VALUES ("Unidade Principal", "Endereço Padrão");

CREATE TABLE usuarios (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(120) NOT NULL,
    cpf VARCHAR(20) UNIQUE NOT NULL,
    email VARCHAR(120) UNIQUE NOT NULL,
    senha VARCHAR(255) NOT NULL,
    telefone VARCHAR(20),
    perfil ENUM('paciente','medico','profissional','administrador') NOT NULL,
    conselho VARCHAR(30),
    especialidade VARCHAR(80),
    unidade_id INT,
    criado_em DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (unidade_id) REFERENCES unidades(id)
);

CREATE TABLE alas (
    id INT AUTO_INCREMENT PRIMARY KEY,
    unidade_id INT NOT NULL,
    nome VARCHAR(100) NOT NULL,
    descricao VARCHAR(255),
    criado_em DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN FOREIGN KEY (unidade_id) REFERENCES unidades(id)
);

CREATE TABLE leitos (
    id INT AUTO_INCREMENT PRIMARY KEY,
    ala_id INT NOT NULL,
    numero INT NOT NULL,
    ocupado TINYINT DEFAULT 0,
    paciente_id INT DEFAULT NULL,
    FOREIGN KEY (ala_id) REFERENCES alas(id),
    FOREIGN KEY (paciente_id) REFERENCES usuarios(id)
);

CREATE TABLE internacoes (
    id INT AUTO_INCREMENT PRIMARY KEY,
    paciente_id INT NOT NULL,
    leito_id INT NOT NULL,
    profissional_id INT NOT NULL,
    data_entrada DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    data_alta DATETIME DEFAULT NULL,
    status ENUM('ativa','alta','transferida') DEFAULT 'ativa',
    FOREIGN KEY (paciente_id) REFERENCES usuarios(id),
    FOREIGN KEY (leito_id) REFERENCES leitos(id),
    FOREIGN KEY (profissional_id) REFERENCES usuarios(id)
);

CREATE TABLE evolucoes (
    id INT AUTO_INCREMENT PRIMARY KEY,
    internacao_id INT NOT NULL,
    profissional_id INT NOT NULL,
    texto TEXT NOT NULL,
    criado_em DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (internacao_id) REFERENCES internacoes(id),
    FOREIGN KEY (profissional_id) REFERENCES usuarios(id)
);

CREATE TABLE consultas (
    id INT AUTO_INCREMENT PRIMARY KEY,
    paciente_id INT NOT NULL,
    medico_id INT NOT NULL,
    data_hora DATETIME NOT NULL,
    status ENUM('agendada','realizada','cancelada') DEFAULT 'agendada',
    criado_em DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (paciente_id) REFERENCES usuarios(id),
    FOREIGN KEY (medico_id) REFERENCES usuarios(id)
);

CREATE TABLE auditoria (
    id INT AUTO_INCREMENT PRIMARY KEY,
    usuario_id INT,
    acao VARCHAR(100) NOT NULL,
    detalhes TEXT,
    unidade_id INT,
    criado_em DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (usuario_id) REFERENCES usuarios(id),
    FOREIGN KEY (unidade_id) REFERENCES unidades(id)
);



/* código para cadastro de um usuário administrador inicial*/
/*INSERT INTO usuarios (nome, cpf, email, senha, telefone, perfil)
VALUES (
    'Administrador', 
    '00000000000', 
    'admin@vida.com',
    '$2b$12$4qSp6XoX8lt6kc9Kp9HkT.46xNn7Hbxqo5ZMBNQ3OXs4k71bWy22',
    '0000000000',
    'admin'
);*/
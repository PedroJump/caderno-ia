INSERT INTO materia (nome)
VALUES ('Biologia'), ('História'), ('Matemática');

INSERT INTO nota (titulo, texto, materia_id) VALUES
    ('Fotossíntese', 'Plantas convertem luz em energia química.', 1),
    ('Revolução Francesa', 'Em 1789, a crise levou aos Estados Gerais.', 2),
    ('Mitocôndria', 'Organela responsável pela respiração celular.', 1),
    ('Ideias soltas', 'Revisar tudo antes da prova.', NULL);
    
INSERT INTO pergunta (nota_id, enunciado, resposta) VALUES
    (1, 'O que a fotossíntese produz?', 'Glicose e oxigênio.'),
    (1, 'Onde ela acontece?', 'Nos cloroplastos.'),
    (2, 'Em que ano começou?', '1789.');
  
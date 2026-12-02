INSERT INTO jogador (nome, idade, nacionalidade, numero_camisa, jogos_disputados) VALUES
('Guglielmo Vicario', 29, 'Itália', 1, 62),
('Antonin Kinsky', 22, 'República Tcheca', 31, 14),
('Micky van de Ven', 24, 'Países Baixos', 37, 55),
('Cristian Romero', 28, 'Argentina', 17, 70),
('Radu Dragusin', 24, 'Romênia', 6, 38),
('Destiny Udogie', 23, 'Itália', 13, 58),
('Pedro Porro', 26, 'Espanha', 23, 64),
('Rodrigo Bentancur', 29, 'Uruguai', 30, 66),
('Lucas Bergvall', 20, 'Suécia', 15, 30),
('James Maddison', 29, 'Inglaterra', 10, 60),
('Pape Sarr', 23, 'Senegal', 29, 52),
('Dejan Kulusevski', 26, 'Suécia', 21, 67),
('Mohammed Kudus', 25, 'Gana', 20, 28),
('Richarlison', 28, 'Brasil', 9, 59),
('Dominic Solanke', 28, 'Inglaterra', 19, 48),
('Brennan Johnson', 24, 'País de Gales', 22, 61),
('Mathys Tel', 20, 'França', 11, 26),
('Archie Gray', 20, 'Inglaterra', 14, 34),
('Mikey Moore', 19, 'Inglaterra', 47, 9);

INSERT INTO atacante (id_jogador, gols, finalizacoes, finalizacoes_certas) VALUES
(12, 3, 25, 12),
(13, 5, 40, 18),
(14, 7, 55, 27),
(15, 9, 70, 33),
(16, 6, 48, 22),
(17, 4, 30, 14);

INSERT INTO meio_campista (id_jogador, assistencias, passes, passes_certos) VALUES
(8, 2, 1100, 980),
(9, 3, 800, 700),
(10, 8, 950, 820),
(11, 2, 1000, 900),
(12, 6, 700, 590),
(18, 2, 900, 810);

INSERT INTO zagueiro (id_jogador, desarmes, interceptacoes, faltas) VALUES
(3, 35, 28, 12),
(4, 42, 30, 25),
(5, 30, 22, 14),
(6, 38, 20, 18),
(7, 33, 18, 16),
(18, 20, 15, 9);

INSERT INTO goleiro (id_jogador, defesas, gols_sofridos, clean_sheets) VALUES
(1, 70, 28, 6),
(2, 25, 10, 2);

INSERT INTO adversario (nome_adversario, pais, estadio) VALUES
('Arsenal', 'Inglaterra', 'Emirates Stadium'),
('Chelsea', 'Inglaterra', 'Stamford Bridge'),
('Manchester City', 'Inglaterra', 'Etihad Stadium'),
('Liverpool', 'Inglaterra', 'Anfield'),
('Manchester United', 'Inglaterra', 'Old Trafford'),
('Real Madrid', 'Espanha', 'Santiago Bernabéu'),
('Barcelona', 'Espanha', 'Camp Nou'),
('Bayern Munich', 'Alemanha', 'Allianz Arena'),
('Borussia Dortmund', 'Alemanha', 'Signal Iduna Park'),
('Paris Saint-Germain', 'França', 'Parc des Princes'),
('Juventus', 'Itália', 'Allianz Stadium'),
('Inter de Milão', 'Itália', 'San Siro');

INSERT INTO partida (data, local, nome_adversario, gols_tottenham, gols_adversario) VALUES
('2026-08-15', 'Tottenham Hotspur Stadium', 'Manchester United', 2, 0),
('2026-08-22', 'Anfield', 'Liverpool', 1, 3),
('2026-08-29', 'Tottenham Hotspur Stadium', 'Chelsea', 1, 1),
('2026-09-12', 'Emirates Stadium', 'Arsenal', 0, 2),
('2026-09-19', 'Tottenham Hotspur Stadium', 'Manchester City', 2, 2),
('2026-09-30', 'Allianz Arena', 'Bayern Munich', 1, 2),
('2026-10-17', 'Tottenham Hotspur Stadium', 'Juventus', 3, 1),
('2026-10-24', 'Parc des Princes', 'Paris Saint-Germain', 1, 1),
('2026-11-07', 'Tottenham Hotspur Stadium', 'Arsenal', 4, 1),
('2026-11-14', 'Stamford Bridge', 'Chelsea', 2, 0),
('2026-11-21', 'San Siro', 'Inter de Milão', 2, 1),
('2026-11-28', 'Tottenham Hotspur Stadium', 'Real Madrid', 0, 1);


INSERT INTO participacao (id_partida, id_jogador, tempo_jogado, titular, gols_partida, assistencias_partida) VALUES
(1, 1, 90, TRUE, 0, 0), (1, 4, 90, TRUE, 0, 0), (1, 10, 85, TRUE, 0, 1), (1, 15, 90, TRUE, 1, 0),
(1, 13, 75, TRUE, 1, 0), (1, 8, 90, TRUE, 0, 0), (1, 17, 15, FALSE, 0, 0),

(2, 1, 90, TRUE, 0, 0), (2, 3, 90, TRUE, 0, 0), (2, 4, 90, TRUE, 0, 0), (2, 10, 70, TRUE, 0, 0),
(2, 12, 90, TRUE, 1, 0), (2, 14, 60, TRUE, 0, 0), (2, 16, 30, FALSE, 0, 1),

(3, 1, 90, TRUE, 0, 0), (3, 5, 90, TRUE, 0, 0), (3, 11, 90, TRUE, 0, 0), (3, 10, 80, TRUE, 0, 1),
(3, 15, 90, TRUE, 1, 0), (3, 13, 90, TRUE, 0, 0), (3, 9, 10, FALSE, 0, 0),

(4, 1, 90, TRUE, 0, 0), (4, 6, 90, TRUE, 0, 0), (4, 7, 90, TRUE, 0, 0), (4, 8, 90, TRUE, 0, 0),
(4, 14, 65, TRUE, 0, 0), (4, 16, 90, TRUE, 0, 0), (4, 18, 25, FALSE, 0, 0),

(5, 1, 90, TRUE, 0, 0), (5, 3, 90, TRUE, 0, 0), (5, 10, 90, TRUE, 1, 0), (5, 12, 90, TRUE, 0, 1),
(5, 15, 85, TRUE, 1, 0), (5, 9, 70, TRUE, 0, 0), (5, 17, 20, FALSE, 0, 0),

(6, 1, 90, TRUE, 0, 0), (6, 4, 90, TRUE, 0, 0), (6, 7, 90, TRUE, 0, 0), (6, 11, 80, TRUE, 0, 0),
(6, 13, 90, TRUE, 1, 0), (6, 10, 90, TRUE, 0, 1), (6, 14, 10, FALSE, 0, 0),

(7, 1, 90, TRUE, 0, 0), (7, 3, 90, TRUE, 0, 0), (7, 6, 90, TRUE, 0, 1), (7, 8, 90, TRUE, 0, 0),
(7, 15, 80, TRUE, 2, 0), (7, 16, 90, TRUE, 1, 1), (7, 10, 60, TRUE, 0, 1),

(8, 2, 90, TRUE, 0, 0), (8, 5, 90, TRUE, 0, 0), (8, 3, 90, TRUE, 0, 0), (8, 9, 90, TRUE, 0, 0),
(8, 12, 90, TRUE, 0, 0), (8, 17, 75, TRUE, 1, 0), (8, 13, 60, TRUE, 0, 1),

(9, 1, 90, TRUE, 0, 0), (9, 4, 90, TRUE, 0, 0), (9, 10, 85, TRUE, 1, 2), (9, 15, 90, TRUE, 2, 0),
(9, 14, 45, FALSE, 1, 0), (9, 16, 90, TRUE, 0, 1), (9, 11, 90, TRUE, 0, 0),

(10, 1, 90, TRUE, 0, 0), (10, 3, 90, TRUE, 0, 0), (10, 7, 90, TRUE, 0, 1), (10, 18, 90, TRUE, 0, 0),
(10, 14, 70, TRUE, 1, 0), (10, 13, 90, TRUE, 1, 0), (10, 10, 60, FALSE, 0, 1),

(11, 2, 90, TRUE, 0, 0), (11, 4, 90, TRUE, 0, 0), (11, 6, 90, TRUE, 0, 0), (11, 8, 90, TRUE, 0, 1),
(11, 15, 90, TRUE, 1, 0), (11, 12, 90, TRUE, 1, 0), (11, 9, 20, FALSE, 0, 0),

(12, 1, 90, TRUE, 0, 0), (12, 4, 90, TRUE, 0, 0), (12, 3, 90, TRUE, 0, 0), (12, 10, 90, TRUE, 0, 0),
(12, 15, 90, TRUE, 0, 0), (12, 16, 80, TRUE, 0, 0), (12, 17, 10, FALSE, 0, 0);
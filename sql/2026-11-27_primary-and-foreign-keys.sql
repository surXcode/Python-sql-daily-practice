-- Practice: Primary and foreign keys
-- Date sequence: 27 November 2026 (learning-plan order; not a historical commit claim).

CREATE TABLE teams (
    team_id INT PRIMARY KEY,
    team_name VARCHAR(50) NOT NULL
);
CREATE TABLE team_members (
    member_id INT PRIMARY KEY,
    team_id INT NOT NULL,
    FOREIGN KEY (team_id) REFERENCES teams(team_id)
);

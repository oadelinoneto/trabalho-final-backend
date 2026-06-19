PRAGMA foreign_keys = ON;

-- Tabela de ativoss
CREATE TABLE IF NOT EXISTS ativos (
    codigo TEXT NOT NULL PRIMARY KEY
        CHECK (
            codigo GLOB '[A-Z][A-Z][A-Z][A-Z][0-9]'
            OR codigo GLOB '[A-Z][A-Z][A-Z][A-Z][0-9][0-9]'
        ),

    cnpj TEXT NOT NULL UNIQUE
        CHECK (
            length(trim(cnpj)) = 14
            AND cnpj GLOB '[0-9]*'
        ),

    nome TEXT NOT NULL
        CHECK (
            length(trim(nome)) BETWEEN 5 AND 50
        )
);

-- Tabela de operações
CREATE TABLE IF NOT EXISTS operacoes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,

    data TEXT DEFAULT CURRENT_DATE NOT NULL
    CHECK (
        length(trim(data)) > 0
    ),

    codigo_ativo TEXT NOT NULL,

    tipo_operacao TEXT NOT NULL
        CHECK (
            tipo_operacao IN ('COMPRA', 'VENDA')
        ),

    quantidade INTEGER NOT NULL
        CHECK (
            quantidade > 0
        ),

    valor_unitario REAL NOT NULL
        CHECK (
            valor_unitario >= 0
            AND round(valor_unitario, 2) = valor_unitario
        ),

    valor_bruto REAL NOT NULL
        CHECK (
            valor_bruto >= 0
            AND round(valor_bruto, 2) = valor_bruto
        ),

    taxas REAL NOT NULL
        CHECK (
            taxas >= 0
            AND round(taxas, 2) = taxas
        ),

    valor_liquido REAL NOT NULL
        CHECK (
            valor_liquido >= 0
            AND round(valor_liquido, 2) = valor_liquido
        ),

    FOREIGN KEY (codigo_ativo)
        REFERENCES ativos(codigo)
        ON UPDATE CASCADE
        ON DELETE RESTRICT
);

-- Índice para acelerar consultas por ativos
CREATE INDEX IF NOT EXISTS idx_operacao_codigo_ativo
    ON operacoes(codigo_ativo);

-- Índice para consultas por data
CREATE INDEX IF NOT EXISTS idx_operacao_data
    ON operacoes(data);
USE byteburger;

INSERT INTO produtos
    (nome, categoria_id, preco, descricao, disponivel)
VALUES
    (
        'Hambúrguer Artesanal',
        (SELECT id FROM categorias WHERE nome = 'Hambúrgueres'),
        20.00,
        'Pão artesanal, hambúrguer, alface, picles, tomate e queijo cheddar.',
        1
    ),
    (
        'Triple Cheddar',
        (SELECT id FROM categorias WHERE nome = 'Hambúrgueres'),
        21.00,
        'Pão, três hambúrgueres, queijo cheddar e alface.',
        1
    ),
    (
        'Coca-Cola 350ml',
        (SELECT id FROM categorias WHERE nome = 'Bebidas'),
        6.00,
        'Coca-Cola 350ml',
        0
    ),
    (
        'Batata Frita',
        (SELECT id FROM categorias WHERE nome = 'Acompanhamentos'),
        15.00,
        'Batata frita ondulada.',
        1
    ),
    (
        'Açaí',
        (SELECT id FROM categorias WHERE nome = 'Sobremesas'),
        17.00,
        'Açaí no copo, 3 complementos à sua escolha.',
        1
    );
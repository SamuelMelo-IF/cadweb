
function autoComplete(inputSelector) {

    var inputElement = $(inputSelector);

    // Verifica se o campo existe.
    if (!inputElement.length) {
        return;
    }

    // Evita inicializar o mesmo campo mais de uma vez.
    if (inputElement.data('ui-autocomplete')) {
        return;
    }

    var buscaUrl = inputElement.data('url');
    var hiddenSelector = inputElement.data('hidden');

    // Verifica se os atributos necessários foram informados.
    if (!buscaUrl || !hiddenSelector) {
        console.error('Autocomplete: URL ou campo hidden não informado.');
        return;
    }

    inputElement.autocomplete({

        minLength: 1,

        appendTo: 'body',

        position: {
            my: 'left top',
            at: 'left bottom',
            collision: 'flip'
        },

        source: function(request, response) {

            $.ajax({

                url: buscaUrl,

                type: 'GET',

                dataType: 'json',

                data: {
                    q: request.term
                },

                success: function(data) {

                    response($.map(data, function(item) {

                        return {
                            label: item.nome,
                            value: item.nome,
                            id: item.id
                        };

                    }));

                },

                error: function(xhr, status, error) {

                    console.error('Erro ao buscar dados:', error);

                    response([]);

                }

            });

        },

        select: function(event, ui) {

            // Guarda o ID do registro selecionado.
            $(hiddenSelector).val(ui.item.id);

        },

        change: function(event, ui) {

            // Se não houver uma opção válida selecionada,
            // limpa o campo hidden.
            if (!ui.item) {
                $(hiddenSelector).val('');
            }

        }

    });

    // Limpa o ID quando o usuário altera o texto digitado.
    inputElement.on('input', function() {

        $(hiddenSelector).val('');

    });

}


// Função para carregar a imagem no canvas.
function loadImage(base64Image, targetCanvas) {

    var img = new Image();

    img.onload = function() {

        var canvas = typeof targetCanvas === 'string'
            ? document.getElementById(targetCanvas)
            : targetCanvas;

        if (!canvas) {
            return;
        }

        const ctx = canvas.getContext('2d');

        var canvasWidth = canvas.width;
        var canvasHeight = canvas.height;

        var imgWidth = img.width;
        var imgHeight = img.height;

        var scaleWidth = canvasWidth / imgWidth;
        var scaleHeight = canvasHeight / imgHeight;

        var scale = Math.min(scaleWidth, scaleHeight);

        var newWidth = imgWidth * scale;
        var newHeight = imgHeight * scale;

        var offsetX = (canvasWidth - newWidth) / 2;
        var offsetY = (canvasHeight - newHeight) / 2;

        ctx.clearRect(0, 0, canvasWidth, canvasHeight);

        ctx.drawImage(
            img,
            offsetX,
            offsetY,
            newWidth,
            newHeight
        );

    };

    img.src = base64Image;

}

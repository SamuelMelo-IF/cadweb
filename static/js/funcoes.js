
function autoComplete(inputSelector) {

    var inputElement = $(inputSelector);
    var buscaUrl = inputElement.data('url');
    var hiddenSelector = inputElement.data('hidden');

    inputElement.autocomplete({

        source: function(request, response) {

            $.ajax({
                url: buscaUrl,
                dataType: "json",

                data: {
                    q: request.term
                },

                success: function(data) {

                    response($.map(data, function(item) {

                        return {
                            label: item.label,
                            value: item.label,
                            id: item.value
                        };

                    }));

                },

                error: function() {
                    response([]);
                }

            });

        },

        select: function(event, ui) {

            $(hiddenSelector).val(ui.item.id);

        }

    });

    // Limpa o ID quando o texto da categoria é alterado.
    inputElement.on('input', function() {

        $(hiddenSelector).val('');

    });

}


// Função para carregar a imagem no canvas.
function loadImage(base64Image, targetCanvas) {

    var img = new Image();

    img.onload = function() {

        // Aceita tanto o elemento canvas quanto seu ID.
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

        // Mantém a proporção original da imagem.
        var scaleWidth = canvasWidth / imgWidth;
        var scaleHeight = canvasHeight / imgHeight;

        var scale = Math.min(scaleWidth, scaleHeight);

        var newWidth = imgWidth * scale;
        var newHeight = imgHeight * scale;

        // Centraliza a imagem no canvas.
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

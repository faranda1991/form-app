// static/js/personal.js 

$(document).ready(function() {
  // Manejar RUT
  $('#habilitarRUT').change(function() {
    if ($(this).is(':checked')) {
      $('#rutField').prop('disabled', false);
    } else {
      $('#rutField').prop('disabled', true).val('');
    }
  });

  // Validación RUT
  $.validator.addMethod("validarRUT", function(value, element) {
    if ($(element).is(':disabled') || value === '') return true;
    return /^\d{8}$/.test(value);
  }, "Por favor ingrese un RUT válido de 8 dígitos.");

  // Validación mejorada para teléfono
  $.validator.addMethod("validarTelefono", function(value, element) {
    if (this.optional(element)) return true;
    
    const errorMap = [
      "Número inválido",
      "Código de país inválido",
      "Número demasiado corto",
      "Número demasiado largo",
      "Número inválido"
    ];
    
    const error = iti.getValidationError();
    if (error > -1) {
      this.settings.messages.telefono.validarTelefono = errorMap[error] || "Número inválido";
      return false;
    }
    return iti.isValidNumber();
  }, "Por favor ingrese un número válido");

  // Inicializar validación
  $("#mainForm").validate({
    rules: {
      telefono: {
        required: true,
        validarTelefono: true
      },
      RUT: {
        validarRUT: true
      }
    }
  });

  // Configuración avanzada de teléfono
  var telefonoInput = document.querySelector("#telefono");
  var iti = window.intlTelInput(telefonoInput, {
    preferredCountries: ['ar', 'cl', 'uy', 'us', 'mx', 'bo', 'de', 'es', 'fr', 'it', 'gb', 'br', 'nl', 'be', 'at', 'ch'],
    placeholderNumberType: "MOBILE",
    autoPlaceholder: "aggressive",
    separateDialCode: false,
    geoIpLookup: function(callback) {
      $.get("https://ipinfo.io", function() {}, "jsonp").always(function(resp) {
        var countryCode = (resp && resp.country) ? resp.country : "ar";
        callback(countryCode);
      });
    },
    utilsScript: "https://cdnjs.cloudflare.com/ajax/libs/intl-tel-input/17.0.19/js/utils.js"
  });
});
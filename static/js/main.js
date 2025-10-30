// static/js/main.js

$(document).ready(function() {
    $('#habilitarRUT').change(function() {
        if ($(this).is(':checked')) {
          $('#rutField').prop('disabled', false);
        } else {
          $('#rutField').prop('disabled', true).val('');
        }
      });
    
      // Agregar validación personalizada para RUT (acepta solo 8 dígitos)
      $.validator.addMethod("validarRUT", function(value, element) {
        // Si el campo está deshabilitado o vacío, se considera válido (insertará NULL)
        if ($(element).is(':disabled') || value === '') {
          return true;
        }
        // Valida que el RUT consista en exactamente 8 dígitos
        return /^\d{8}$/.test(value);
      }, "Por favor ingrese un RUT válido de 8 dígitos.");
    
      // Inicializar validación del formulario (incluye las reglas para RUT y teléfono)
      $("#mainForm").validate({
        rules: {
          telefono: {
            required: true,
            validarTelefono: true
          },
          RUT: {
            validarRUT: true
          }
          // Otras reglas de validación...
        }
      });


      
    // Función para inicializar el Date Range Picker en un grupo
    function initPlugins($group) {
      $group.find('input.date-range').daterangepicker({
        autoUpdateInput: false,
        autoApply: true,  // Con esta opción, el picker toma las fechas al segundo clic sin requerir botón "Seleccionar"
        locale: {
          format: 'YYYY-MM-DD',
          separator: ' - ',
          applyLabel: 'Seleccionar',
          cancelLabel: 'Cancelar',
          daysOfWeek: ['Do', 'Lu', 'Ma', 'Mi', 'Ju', 'Vi', 'Sa'],
          monthNames: ['Enero', 'Febrero', 'Marzo', 'Abril', 'Mayo', 'Junio',
                       'Julio', 'Agosto', 'Septiembre', 'Octubre', 'Noviembre', 'Diciembre']
        }
      }).on('apply.daterangepicker', function(ev, picker) {
        $(this).val(picker.startDate.format('YYYY-MM-DD') + ' - ' + picker.endDate.format('YYYY-MM-DD'));
      });
    }
  
    // Inicializar el primer grupo al cargar la página
    let busquedaIndex = 0;
    let templateHtml = $('#busqueda-template').html();
    let $newGroup = $(templateHtml.replace(/{index}/g, busquedaIndex));
    $('#busqueda-container').append($newGroup);
    initPlugins($newGroup);
    busquedaIndex++;
  
    // Agregar nuevos grupos de citas
    $('#add-busqueda').click(function() {
      let templateHtml = $('#busqueda-template').html();
      let $newGroup = $(templateHtml.replace(/{index}/g, busquedaIndex));
      $('#busqueda-container').append($newGroup);
      initPlugins($newGroup);
      busquedaIndex++;
    });
  
    // Manejar la eliminación de grupos de citas
    $(document).on('click', '.btn-remove', function() {
      if ($('.busqueda-group').length > 1) {
        $(this).closest('.busqueda-group').remove();
      } else {
        alert('Debe haber al menos una solicitud de cita');
      }
    });
  
    // Inicializar intl-tel-input para el campo teléfono
    var telefonoInput = document.querySelector("#telefono");
    var iti = window.intlTelInput(telefonoInput, {
      initialCountry: "auto",
      geoIpLookup: function(callback) {
        $.get("https://ipinfo.io", function() {}, "jsonp").always(function(resp) {
          var countryCode = (resp && resp.country) ? resp.country : "us";
          callback(countryCode);
        });
      },
      utilsScript: "https://cdnjs.cloudflare.com/ajax/libs/intl-tel-input/17.0.19/js/utils.js"
    });
  
    // Validación personalizada para el teléfono con jQuery Validate
    $.validator.addMethod("validarTelefono", function(value, element) {
      return this.optional(element) || iti.isValidNumber();
    }, "Por favor ingrese un número de teléfono válido.");
  
    $("#mainForm").validate({
      rules: {
        telefono: {
          required: true,
          validarTelefono: true
        }
        // Agregar reglas adicionales si es necesario
      }
    });
  });
  
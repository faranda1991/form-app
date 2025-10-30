// static/js/citas.js
$(document).ready(function() {

    // Función para inicializar el Date Range Picker en un grupo
    function initPlugins($group) {
      $group.find('input.date-range').daterangepicker({
        autoUpdateInput: false,
        autoApply: true,  // Toma las fechas automáticamente al seleccionar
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
  
    // Inicializar el primer grupo de citas al cargar la página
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
  
    // Se asume que la parte de intl-tel-input y validación de teléfono se inicializan en otro JS (por ejemplo, en personal.js)
  });
  
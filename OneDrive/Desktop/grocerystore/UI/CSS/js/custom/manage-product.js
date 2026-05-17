// var productModal = $("#productModal");
//     $(function () {

//         //JSON data by API call
//         $.get(productListApiUrl, function (response) {
//             if(response) {
//                 var table = '';
//                 $.each(response, function(index, product) {
//                     table += '<tr data-id="'+ product.product_id +'" data-name="'+ product.name +'" data-unit="'+ product.um_id +'" data-price="'+ product.price_per_unit +'">' +
//                         '<td>'+ product.name +'</td>'+
//                         '<td>'+ product.um_name +'</td>'+
//                         '<td>'+ product.price_per_unit +'</td>'+
//                         '<td><span class="btn btn-xs btn-danger delete-product">Delete</span></td></tr>';
//                 });
//                 $("table").find('tbody').empty().html(table);
//             }
//         });
//     });

//     $(document).on("click", ".edit-product", function (){
//         var tr = $(this).closest('tr');
//         $("#id").val(tr.data('id'));
//         $("#name").val(tr.data('name'));
//         $("#unit").val(tr.data('unit'));
//         $("#price").val(tr.data('price'));
//         productModal.find('.modal-title').text('Edit Product');
//         productModal.modal('show');
//     });

//     // Save Product
//     $("#saveProduct").on("click", function () {
//         // If we found id value in form then update product detail
//         var data = $("#productForm").serializeArray();
//         var requestPayload = {
//             product_name: null,
//             um_id: null,
//             price_per_unit: null
//         };
//         for (var i=0;i<data.length;++i) {
//             var element = data[i];
//             switch(element.name) {
//                 case 'name':
//                     requestPayload.product_name = element.value;
//                     break;
//                 case 'um':
//                     requestPayload.um_id = element.value;
//                     break;
//                 case 'price':
//                     requestPayload.price_per_unit = element.value;
//                     break;
//             }
//         }
//         callApi("POST", productSaveApiUrl, {
//             'data': JSON.stringify(requestPayload)
//         });
//     });

//     $(document).on("click", ".delete-product", function (){
//         var tr = $(this).closest('tr');
//         var data = {
//             product_id : tr.data('id')
//         };
//         var isDelete = confirm("Are you sure to delete "+ tr.data('name') +" item?");
//         if (isDelete) {
//             callApi("POST", productDeleteApiUrl, data);
//         }
//     });

//     productModal.on('hide.bs.modal', function(){
//         $("#id").val('0');
//         $("#name, #unit, #price").val('');
//         productModal.find('.modal-title').text('Add New Product');
//     });

//     productModal.on('show.bs.modal', function(){
//         //JSON data by API call
//         $.get(uomListApiUrl, function (response) {
//             if(response) {
//                 var options = '<option value="">--Select--</option>';
//                 $.each(response, function(index, um) {
//                     options += '<option value="'+ um.um_id +'">'+ um.um_name +'</option>';
//                 });
//                 $("#uoms").empty().html(options);
//             }
//         });
//     });
$(document).ready(function() {
    loadProducts();
    loadUnits();

    // Save button click
    $('#saveProduct').on('click', function() {
        const name = $('#name').val().trim();
        const um_id = $('#um').val();
        const price = $('#price').val();

        if (name === '' || price === '' || um_id === '') {
            alert('Please fill all fields');
            return;
        }

        $.ajax({
            url: '/insertProduct',
            type: 'POST',
            contentType: 'application/json',
            data: JSON.stringify({
                name: name,
                um_id: um_id,
                price_per_unit: price
            }),
            success: function(response) {
                alert('✅ Product added successfully!');
                $('#productModal').modal('hide');
                loadProducts(); // Refresh product list
            },
            error: function(err) {
                console.error(err);
                alert('Failed to add product.');
            }
        });
    });
});


// Load all products
function loadProducts() {
    $.get('/getProducts', function(products) {
        let rows = '';
        products.forEach(p => {
            rows += `
                <tr>
                    <td>${p.name}</td>
                    <td>${p.um_name}</td>
                    <td>${p.price_per_unit}</td>
                    <td>
                        <button class="btn btn-sm btn-danger" onclick="deleteProduct(${p.product_id})">Delete</button>
                    </td>
                </tr>
            `;
        });
        $('table tbody').html(rows);
    });
}

// Load UM list
function loadUnits() {
    $.get('/getUM', function(um) {
        let options = '<option value="">Select Unit</option>';
        um.forEach(u => {
            options += `<option value="${u.um_id}">${u.um_name}</option>`;
        });
        $('#um').html(options);
    });
}

// Delete product
function deleteProduct(product_id) {
    if (!confirm('Are you sure you want to delete this product?')) return;

    $.ajax({
        url: '/deleteProduct',
        type: 'POST',
        contentType: 'application/json',
        data: JSON.stringify({ product_id: product_id }),
        success: function() {
            alert('Product deleted successfully!');
            loadProducts();
        },
        error: function(err) {
            console.error(err);
            alert('Failed to delete product.');
        }
    });
}

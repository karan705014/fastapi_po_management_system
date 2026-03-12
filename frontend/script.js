const API = "http://127.0.0.1:8000"

let products = []

window.onload = function () {

    fetch(API + "/vendors")
        .then(res => res.json())
        .then(data => {

            let vendorSelect = document.getElementById("vendor")

            data.forEach(v => {

                vendorSelect.innerHTML += `
<option value="${v.id}">${v.name}</option>
`

            })

        })

    fetch(API + "/products")
        .then(res => res.json())
        .then(data => {

            products = data

            addRow()

        })

}


function addRow() {

    let table = document.getElementById("productTable").getElementsByTagName("tbody")[0]

    let productOptions = ""

    products.forEach(p => {
        productOptions += `<option value="${p.id}">${p.name}</option>`
    })

    let row = table.insertRow()

    row.innerHTML = `
<td>
<select class="form-control product">
${productOptions}
</select>
</td>

<td>
<input class="form-control qty">
</td>

<td>
<input class="form-control price">
</td>
`
}


function submitPO() {

    let vendor = document.getElementById("vendor").value

    let product = document.querySelectorAll(".product")
    let qty = document.querySelectorAll(".qty")
    let price = document.querySelectorAll(".price")

    let items = []

    for (let i = 0; i < product.length; i++) {

        items.push({
            product_id: parseInt(product[i].value),
            quantity: parseInt(qty[i].value),
            price: parseFloat(price[i].value)
        })

    }

    fetch(API + "/purchase-orders", {

        method: "POST",

        headers: {
            "Content-Type": "application/json"
        },

        body: JSON.stringify({

            vendor_id: parseInt(vendor),
            items: items

        })

    })
        .then(res => res.json())
        .then(data => alert("PO Created Total: " + data.total))

}

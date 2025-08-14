const loadAllproduct = () =>{
    fetch('https://fakestoreapi.com/products')
        .then(res => res.json())
        .then(data => {
            // console.log(data);
            displayProduct(data);
        });
};

const displayProduct = (products) =>{
    const productsContainer = document.getElementById("product_container");

    products.forEach((product) => {
        // console.log(product);
        const div = document.createElement("div");

        div.innerHTML = `
            <img src="" alt="">
            <h5>Md Ashik Prodhan</h5>
            <p></p>
            <button>Details</button>
            <button>Add to Cart</button>
        
        `;
        productsContainer.appendChild(div);
    });
}


loadAllproduct();
fetch("https://jsonplaceholder.typicode.com/users")
    .then(res => res.json())
    // .then(res => console.log(res))
    // .then(data =>{
    //     console.log(data);
    // })
    .then(data =>{
        userData_contenir(data)
    })
    .catch((arr) =>{
        console.log(arr);
    });

    const displayData = (userData) =>{
        const contenir = document.getElementById("userData_contenir");

        // userData.forEach(user => {
        //     console.log(user)
        // })

        userData.forEach(user => {
            const div = document.createElement("div");
            div.classList.add("user");

            div.innerHTML = `
                <h3>title</h3>
                <p>Description</p>
                <button>Details</button>
            
                `;
        contenir.appendChild(div);
        });
    }
const arr = ["ashik", "rahim", "tamim", "sakib khan", "ratul islam", "border sir", "bangladesh"];

const fun = (array) =>{
    let begrides = array[0];

    for (let i = 0; i < array.length; i++){
        const element = array[i];

        if (element.length > begrides.length){
            begrides = element;
        }
    }
    return begrides;
};

const ans = fun(arr);

console.log(ans);
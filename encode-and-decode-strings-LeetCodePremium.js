function decode(str){
    const listString = []

   let steps = parseInt(str[0])
    let buffer = "";
    let index = 1; 
    while(index < str.length){
        buffer+=str[index]
        if(buffer.length === steps){
            listString.push(buffer)
            buffer = ""
            steps = parseInt(str[++index])
        }
        index++
        } 
    return listString
}

function encode(listString){
 srtResult = ""
 
listString.forEach(element => {
    srtResult+=`${element.length}${element}`
});

 return srtResult;
}

const input = ["i","4love","my", "family"]

const codificado = encode(input)
console.log(codificado)
const decodificado = decode(codificado)

console.log(decodificado)
/**
 * @param {string} s
 * @return {string}
 */
const esLetra = (caracter) => {
	let ascii = caracter.toUpperCase().charCodeAt(0);
	return ascii > 64 && ascii < 91;
};

var reverseWords = function(s) {
    let buffer ='';
    let result ='';
    for(character of s){
        if(character !== ' '){ // Si el char es distinto de espacio procesar
           buffer = `${buffer}${character}`;
        }else if(buffer.length > 0){
          result = (result.length === 0)? buffer.concat(result): buffer.concat(' ',result);
          buffer = '';    
        }
    }
    if( buffer.length > 0 ){
      result = (result.length === 0)? buffer.concat(result): buffer.concat(' ',result);
    }
    return result
};

var reverseWords1 = function(s) {
    return s.replace(/\s{2,}/g, ' ').trim().split(" ").reverse().join(" ")
};


const s = " EPY2giL";
const res1 = reverseWords1(s);
const res =  reverseWords(s);
console.log(res1===res)
console.log(res);
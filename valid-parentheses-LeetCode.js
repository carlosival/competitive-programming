/**
 * @param {string} s
 * @return {boolean}
 */
 var isValid = function(str) {
  const stack = [] 
  for(let i = 0; i < str.length; i++){
    element = str[i]
    if(element == "(" || element == "[" || element == "{"){ // elemtnos de apertura son insertados en el stack que guarda el orden.
      stack.push(element)
    }
    else if(stack.length === 0){ // es un elemento de cierre y no hay elementos de apertura para comparar en la stack no es valida la secuencia
      return false;
    }else{ 

    top_open = stack.pop();
    if(top_open == "[" && element !="]") // no corresponde la apertua con el cierre
      return false;
    if(top_open == "(" && element !=")") // no corresponde la apertua con el cierre
      return false;
    if(top_open == "{" && element !="}") // no corresponde la apertua con el cierre
      return false;
    }
  };

   return stack.length === 0;
};

console.log(isValid("()[[]]{}"))
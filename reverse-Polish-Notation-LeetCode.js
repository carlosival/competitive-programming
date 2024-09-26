function isOperator(token){
    return token === '+' || 
            token ==='-' || 
            token ==='*' || 
            token ==='/'
   }
   
   function execute(op1,op2,token){
       if(token === '+') return op1 + op2
       if(token === '-') return op1 - op2
       if(token === '*') return op1 * op2
       if(token === '/') {
        const res = op1 / op2
        return res < 0?  Math.ceil(res): Math.floor(res)
    }
   }
   
   /**
    * @param {string[]} tokens
    * @return {number}
    */
   var evalRPN = function(tokens) {
    const stack = []
   
    for(let token of tokens){
        if( !isNaN(token)){
          stack.push(Number(token))
        }else{
            let op2 =  stack.pop()
            let op1 = stack.pop()
            stack.push(execute(op1,op2,token))
        }
    }
    return stack.pop();
   };

   const tokens = ["10","6","9","3","+","-11","*","/","*","17","+","5","+"];
   const result = evalRPN(tokens)
   console.log(result)
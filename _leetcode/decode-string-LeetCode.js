function repetString(str,k){
    let res = str;   
    for(let i= 1;i<k;i++){
       res = `${res}${str}`;
    }
    return res
   }
   
   function isClosetBracket(char){
       return char === ']'
   }
   
   function isLowerEnglishLetter(char){
    return  char.charCodeAt(0) > 96 && char.charCodeAt(0) < 173
   }
   
   
   /**
    * @param {string} s
    * @return {string}
    */
   var decodeString = function(s) {
       let stack = []
       for(let char of s){
         if(!isClosetBracket(char)){
           stack.push(char)
         }else if(isClosetBracket(char)){
            let elem = stack.pop()
            let tmp = ''
            while(isNaN(elem) && elem !== '['){
              tmp = `${elem}${tmp}`
              elem = stack.pop()
            }
            elem = stack.pop()
            let tmpnum = `${elem}`
            while(!isNaN(stack[stack.length-1])){
                elem = stack.pop()
                tmpnum = `${elem}${tmpnum}` 
            }
   
            stack.push(repetString(tmp,parseInt(tmpnum)))
           
         }
       }
   
       return stack.join('')
   };

const s = "3[z]2[2[y]pq4[2[jk]e1[f]]]ef"

const res = decodeString(s)

console.log(res)
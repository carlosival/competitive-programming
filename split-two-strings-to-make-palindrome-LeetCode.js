/**
 * @param {string} a
 * @param {string} b
 * @return {boolean}
 */
var checkPalindromeFormation = function(a, b) {
    return validCrossPalindrome(0, b.length-1, a, b) || 
           validCrossPalindrome(0, a.length-1, b, a)
};

var validPalindrome = function(l, r, str){
    if(l>r){
        return true;
    }

    if(str[l] !== str[r]){
        return false
    }

 return validPalindrome(++l,--r,str)
};


var validCrossPalindrome = function(lprefix, rsufix, stra,strb){
    if(lprefix>rsufix){
        return true;
    }
    if(stra[lprefix] !== strb[rsufix]){
        // try to validate palindrome inside sufix
       return validPalindrome(lprefix,rsufix,strb) ||  validPalindrome(lprefix,rsufix,stra)
    }else{
        return validCrossPalindrome(++lprefix,--rsufix,stra,strb)
    }
};

const a = "aejbaalflrmkswrydwdkdwdyrwskmrlfqizjezd"; 
const b = "uvebspqckawkhbrtlqwblfwzfptanhiglaabjea";  
                                                        

const res = checkPalindromeFormation(a, b)
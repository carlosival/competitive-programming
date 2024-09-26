function divideEquallyString(start, end, strDividendo,strDivisor){
       if(strDividendo.length % (end-start+1) !==0) {return false;}
        let i = 0;
        let j = start;
        while(i < strDividendo.length && strDividendo[i] === strDivisor[j]){
            j++;
            i++;
            if(j > end)j = 0
        }

        return i === strDividendo.length
}


/**
 * @param {string} str1
 * @param {string} str2
 * @return {string}
**/
var gcdOfStrings = function(str1, str2) {
    
    let min = Math.min(str1.length, str2.length)
    let arrMax = null
    let arrMin = null
    
    if(str1.length === min){
        arrMax= str2
        arrMin = str1
    }else{
     arrMax= str1
        arrMin = str2
    }

    
    let ptrSub = min-1

    while(ptrSub > -1){
        if (divideEquallyString(0,ptrSub,arrMax,arrMin) && divideEquallyString(0,ptrSub,arrMin,arrMin)) {
            return arrMin.slice(0,(ptrSub+1)) 
        }


       ptrSub--     
    }

    return "";

};

const str1 = "TAUXXTAUXXTAUXXTAUXXTAUXX"
const str2 = "TAUXX"

const res = gcdOfStrings(str1,str2)

console.log(res)
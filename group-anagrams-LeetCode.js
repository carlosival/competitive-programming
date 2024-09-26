/**
 * @param {string[]} strs
 * @return {string[][]}
 */
var groupAnagrams = function(strs) {
    const arrange = new Map();
     
     strs.forEach( str => {
         str_sort = [...str].sort().join('');
         if(arrange.has(str_sort)){
             arrange.get(str_sort).push(str)
         }else{
          arrange.set(str_sort, [str])
         }
     })

     const mapIterator = arrange.values();
     const result = []
   
     for (const value of mapIterator) {
    result.push(value)
}
 return result
};

const strs = ["eat","tea","tan","ate","nat","bat"]

console.log(groupAnagrams(strs));
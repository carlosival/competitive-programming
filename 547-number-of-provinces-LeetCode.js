/**
 * @param {number[][]} isConnected
 * @return {number}
 */
var findCircleNum = function(isConnected) {
    const already = new Set()
    const cant = {cant: 0}

    for(let i = 0; i < isConnected.length; i++){
       if(!already.has(i)){
         dfs(0,isConnected,[i],already,cant)
       }
    }

    return cant.cant

};

function dfs(currentProc,isConnected,process,already,cant){
   if(currentProc === process.length){ 
       cant.cant+=1
       return
   }

   // add current prov is conected with himself 
   already.add(process[currentProc])

   for(let i = 0; i < isConnected.length; i++){
       if(!already.has(i) && isConnected[process[currentProc]][i]){
           process.push(i)
       }
   }
   
   dfs(++currentProc,isConnected,process,already,cant) 

}

const isConnected = [[1,1,0],[1,1,0],[0,0,1]]
const res = findCircleNum(isConnected)
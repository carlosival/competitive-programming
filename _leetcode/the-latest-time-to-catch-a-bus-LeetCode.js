/**
 * @param {number[]} buses
 * @param {number[]} passengers
 * @param {number} capacity
 * @return {number}
 */
function compareNumbers(a, b) {
    return a - b;
}

var latestTimeCatchTheBus = function(buses, passengers, capacity) {

    buses.sort(compareNumbers);
    passengers.sort(compareNumbers);
    
    let bus = 0;
    let passenger = 0;
    let capacity_counter = 0;
    
    while(bus < buses.length && passenger < passengers.length){
        capacity_counter = 0;
        while(capacity_counter < capacity && passengers[passenger] <= buses[bus]){
    
            capacity_counter++;
            passenger++
        }
        // Si paras por que no hay capacidad ir al siguiente bus
        // Si paras por que el usuario llega mas tarde ir al siguiente bus por que todos los demas llegaran tarde igual
        bus++;
    }
 
    if(bus === buses.length){ // es el ultimo bus
        if(capacity_counter < capacity ){
            let lastbus = buses[bus-1]
            let index = passenger-1;
            
            while( index > -1 ){
                if(passengers[index] !== lastbus){
                    return lastbus
                }
                lastbus--
                index--
            }
             return  lastbus
    
        }else{
            //Sino hay capacidad en el ultimo bus buscar una posicion    
        let lastpass = passengers[passenger-1]
        let index = passenger-1;
        
     
        while( index > -1 ){
            if(passengers[index] !== lastpass){
                return lastpass
            }
            lastpass--
            index--
        }
         // Llegado este punto todos buses estan ocupados y no se pudo encontrar un slot
         // pero como la restriccion dice que minimo el primer pasajero llega a las 2 y el primer bus parte a las 2
         // siempre puede llegar alguien a las 1 y irse en el primer bus de las 2
         return lastpass
        } 
    }else{
        return buses[buses.length-1] // return el ultimo bus
    }
 
 
    }

    const buses1 = [10,20];
    const passengers1 = [2,17,18,19];
    const capacity1 = 2;

    const buses2 = [20,30,10];
    const passengers2 = [19,13,26,4,25,11,21];
    const capacity2 = 2;

    const buses = [3];
    const passengers = [2,4];
    const capacity = 2;

    const buses0 = [6,8,18,17];
    const passengers0 = [6,8,17];
    const capacity0 = 1;

    const res = latestTimeCatchTheBus(buses,passengers,capacity)
    console.log(res)

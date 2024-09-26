var StockSpanner = function() {
    
    this.stack = []; 
 };

 StockSpanner.prototype.next = function(price) {
    let span = 1;
    while(this.stack.length > 0 && price >= this.stack[this.stack.length-1].price ){
      let elem = this.stack.pop()
      span += elem.span
    }
    this.stack.push({span,price})
    return span
};
 
 /** 
  * @param {number} price
  * @return {number}
  */
/*  StockSpanner1.prototype.next = function(price) {
     let span = 0;
     this.stack.push(price)
     let i = this.stack.length-1
     while(i > -1 && price >= this.stack[i]){
      span++;   
      i--;
     }
    return span;
 };
  */
 /** 
  * Your StockSpanner object will be instantiated and called as such:
  * var obj = new StockSpanner()
  * var param_1 = obj.next(price)
  */
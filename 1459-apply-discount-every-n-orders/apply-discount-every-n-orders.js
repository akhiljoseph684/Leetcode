/**
 * @param {number} n
 * @param {number} discount
 * @param {number[]} products
 * @param {number[]} prices
 */
var Cashier = function(n, discount, products, prices) {
    this.i = 0;
    obj = {};
    for(let i = 0; i < products.length; i++){
        obj[products[i]] = prices[i]
    }
    this.price = obj;
    this.discount = discount;
    this.n = n;
};

/** 
 * @param {number[]} product 
 * @param {number[]} amount
 * @return {number}
 */
Cashier.prototype.getBill = function(product, amount) {
    let sum = 0;
    for(let i = 0; i < product.length; i++){
        sum += (this.price[product[i]] * amount[i]);
    }
    this.i++;
    if(this.i % this.n === 0){
        sum = (sum * ((100 - this.discount) / 100))
    }
    return sum;
};

/** 
 * Your Cashier object will be instantiated and called as such:
 * var obj = new Cashier(n, discount, products, prices)
 * var param_1 = obj.getBill(product,amount)
 */
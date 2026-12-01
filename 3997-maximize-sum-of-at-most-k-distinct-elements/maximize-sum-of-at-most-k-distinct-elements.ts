function maxKDistinct(nums: number[], k: number): number[] {
    let arr: number[] = [];
    nums.sort((a, b) => b - a)
    for(let i: number = 0; i < nums.length; i++){
        if(!arr.includes(nums[i])){
            arr.push(nums[i]);
            if(arr.length === k)return arr;
        }
    }
    return arr;
};
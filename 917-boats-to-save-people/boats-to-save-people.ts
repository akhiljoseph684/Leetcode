function numRescueBoats(people: number[], limit: number): number {
    people.sort((a, b) => a - b);
    let left: number = 0;
    let right: number = people.length - 1;
    let count: number = 0;
    while(left <= right){
        if (people[left] + people[right] <= limit) {
            left++;
        }
        right--;
        count++;
    }
    return count;
};
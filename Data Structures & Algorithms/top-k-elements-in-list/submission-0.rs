use std::collections::HashMap;


impl Solution {

    fn top_k_frequent(nums: Vec<i32>, k: i32) -> Vec<i32> {
            let mut hash:HashMap<i32, i32>  = HashMap::new();
            for i in nums{
                if hash.contains_key(&i){
                    *hash.get_mut(&i).unwrap() += 1
                }else{
                    hash.insert(i, 1);
                }
            }
            let mut vec:Vec<i32>=  vec![];
            for _ in 0..k {
                let max_key = hash
                    .iter()
                    .max_by_key(|entry| entry.1)
                    .map(|(key, _)| *key);
                
                if let Some(key) = max_key {
                    vec.push(key);
                    hash.remove(&key);
                }
            }
            
            vec
        }
    }

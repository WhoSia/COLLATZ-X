// E109 open-addressing table keyed by u64 with generation stamps (no clearing per q).
pub struct Tab { keys: Vec<u64>, vals: Vec<u32>, gen: Vec<u32>, cur: u32, mask: usize }

impl Tab {
    pub fn new(bits: u32) -> Tab {
        let n = 1usize << bits;
        Tab { keys: vec![0; n], vals: vec![0; n], gen: vec![0; n], cur: 0, mask: n - 1 }
    }
    pub fn clear(&mut self) {
        self.cur = self.cur.wrapping_add(1);
        if self.cur == 0 { for g in self.gen.iter_mut() { *g = 0; } self.cur = 1; }
    }
    fn slot(&self, k: u64) -> usize {
        let mut z = k;
        z ^= z >> 30; z = z.wrapping_mul(0xbf58_476d_1ce4_e5b9);
        z ^= z >> 27; z = z.wrapping_mul(0x94d0_49bb_1331_11eb);
        z ^= z >> 31;
        (z as usize) & self.mask
    }
    pub fn get(&self, k: u64) -> Option<u32> {
        let mut i = self.slot(k);
        loop {
            if self.gen[i] != self.cur { return None; }
            if self.keys[i] == k { return Some(self.vals[i]); }
            i = (i + 1) & self.mask;
        }
    }
    pub fn insert(&mut self, k: u64, v: u32) {
        let mut i = self.slot(k);
        loop {
            if self.gen[i] != self.cur { self.gen[i] = self.cur; self.keys[i] = k; self.vals[i] = v; return; }
            if self.keys[i] == k { return; }
            i = (i + 1) & self.mask;
        }
    }
}

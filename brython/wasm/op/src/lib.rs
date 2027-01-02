#[unsafe(no_mangle)]
pub extern "C" fn double_first_and_add(x: u32, y: u32) -> u32 {
    (2 * x) + y
}

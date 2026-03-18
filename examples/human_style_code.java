public class SimpleCalc {
    public static int add(int x, int y) {
        return x + y;
    }
    
    public static void main(String[] args) {
        int result = add(5, 3);
        System.out.println(result);
        
        int[] nums = {1, 2, 3};
        for (int i = 0; i < nums.length; i++) {
            System.out.println(nums[i] * 2);
        }
    }
}
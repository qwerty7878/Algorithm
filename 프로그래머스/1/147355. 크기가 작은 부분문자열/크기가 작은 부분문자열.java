class Solution {
    public int solution(String t, String p) {
        int answer = 0;
        long pn = Long.parseLong(p);
        
        for(int i = 0; i <= t.length() - p.length(); i++){
            long curn = Long.parseLong(t.substring(i, i + p.length()));

            if(curn <= pn){
                answer++;
            }
        }
        return answer;
    }
}
class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        distance = [target-i for i in position]
        time = []
        for i in range(len(speed)):
            t = distance[i]/speed[i]
            time.append(t)
        
        pos_time = list(zip(position,time))
        pos_time.sort(key=lambda x: x[0],reverse=True)
        for i in range(len(pos_time)):
            if i == 0:
                last_time = pos_time[0][1]
            else:
                cur_time =  pos_time[i][1]
                if cur_time<=last_time:
                    pos_time[i] = (pos_time[i][0],last_time)
                else:
                    last_time = cur_time
        
        all_reach_time = [i[1] for i in pos_time]

        return len(set(all_reach_time))


        
class Solution:
    def escapeGhosts(self, ghosts: List[List[int]], target: List[int]) -> bool:
        def manhattan_distance(x, y):
            return abs(target[0] - x) + abs(target[1] - y)
        
        # can the ghosts reach the exit before (or at the same time) as us?
        my_distance = manhattan_distance(0, 0)
        for ghost_x, ghost_y in ghosts:
            if my_distance >= manhattan_distance(ghost_x, ghost_y):
                return False
        return True
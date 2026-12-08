class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
        original_color = image[sr][sc]
        if original_color == color:
            return image

        ROWS, COLS = len(image), len(image[0])
        def dfs(sr, sc):
            if(min(sr, sc) < 0 or sr == ROWS or sc == COLS or image[sr][sc] != original_color):
                return 0 

            image[sr][sc] = color
            dfs(sr - 1, sc)
            dfs(sr + 1, sc)
            dfs(sr, sc - 1)
            dfs(sr, sc + 1)

        dfs(sr, sc)

        return image
        
class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
        original_color = image[sr][sc]
        if original_color == color:
            return image

        def dfs(image, sr, sc, color):
            ROWS, COLS = len(image), len(image[0])

            if(min(sr, sc) < 0 or sr == ROWS or sc == COLS or image[sr][sc] != original_color):
                return 0 

            image[sr][sc] = color
            dfs(image, sr - 1, sc, color)
            dfs(image, sr + 1, sc, color)
            dfs(image, sr, sc - 1, color)
            dfs(image, sr, sc + 1, color)

        dfs(image, sr, sc, color)

        return image
        
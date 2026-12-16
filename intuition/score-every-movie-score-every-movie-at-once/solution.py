def scores(movies, taste):
    res = [0 for i in range(len(movies))]
    for i in range(len(res)):
        for j in range(len(taste)):
            res[i] += taste[j]*movies[i][j]
    return res
    pass

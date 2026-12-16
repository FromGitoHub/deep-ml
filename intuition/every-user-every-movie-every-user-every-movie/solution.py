def all_scores(movies, tastes):
    res = [[0 for i in range(len(tastes[0]))] for j in range(len(movies))]
    print(res)
    for i in range(len(res)):
        for j in range(len(res[i])):
            for k in range(len(tastes)):
                res[i][j] += tastes[k][j]*movies[i][k]
    return res
    pass


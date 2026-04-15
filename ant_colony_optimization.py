import numpy as np
import util

def main(d, label):
    base_pheromone = 0.2
    n_ant = len(label)
    n_location = len(label)
    alpha = 10
    beta = 1
    max_iteration = 2160
    evaporation = 0.1

    k = n_ant
    m = n_location
    # Visibility is a proximity each location
    visibility = 1/np.array(d)
    # inf is Infinite
    visibility[visibility == np.inf] = 0
    # Pheromone is a footprint (or smell) other ants
    pheromone = base_pheromone*np.ones((k, m))

    route = np.ones((k, m+1))

    result_route_best = []
    result_distance_best = np.inf
    x_loop_must_break = False

    for iteration in range(max_iteration):
        for i in range(k):
            route[:,0] = 1
            temp_visibility = np.array(visibility)
            for j in range(m-1):
                total = 0
                value_formula = np.zeros(len(label))
                total_probability = np.zeros(len(label))

                location_now = int(route[i,j]-1)

                temp_visibility[:, location_now] = 0

                value_visibility = np.power(temp_visibility[location_now, :], alpha)
                value_pheromone = np.power(pheromone[location_now, :], beta)

                value_visibility = value_visibility[:, np.newaxis]
                value_pheromone = value_pheromone[:, np.newaxis]
                if (np.max(value_pheromone)==0 or np.max(value_visibility)==0):
                    print("Oh no")
                    x_loop_must_break = True
                    break

                value_formula = np.multiply(value_visibility, value_pheromone)
                total = np.sum(value_formula)

                probability = value_formula/total

                total_probability = np.cumsum(probability)

                dice = np.random.random_sample()
                if(np.nonzero(total_probability>dice)[0][0]+1 != 0):
                    location_selected = np.nonzero(total_probability>dice)[0][0]+1
                else:
                    location_selected = np.nonzero(total_probability>dice)[0][0]
                route[i, j+1] = location_selected

            remainder = list(set([i for i in range(1, m+1)])-set(route[i, :-2]))[0]

            route[i, -2] = remainder

            if x_loop_must_break: break

        if x_loop_must_break: break

        optimize_route = np.array(route)

        dict_cost = np.zeros((m, 1))
        for i in range(k):
            s = 0
            for j in range(m-1):
                s = s + d[int(optimize_route[i, j])-1][int(optimize_route[i, j+1])-1]

            dict_cost[i] = s

        if(len(result_route_best)!=0):
            dist_max_loc = np.argmax(dict_cost)
            dict_cost[dist_max_loc] = result_distance_best
            route[dist_max_loc] = result_route_best

        dist_min_loc = np.argmin(dict_cost)
        dist_min_cost = dict_cost[dist_min_loc]

        route_best = route[dist_min_loc, :]
        pheromone = (1-evaporation)*pheromone

        for i in range(k):
            for i in range(m-1):
                dt = 1/dict_cost[i]
                pheromone[int(optimize_route[i, j])-1, int(optimize_route[i, j+1])-1] = pheromone[int(optimize_route[i, j])-1, int(optimize_route[i, j+1])-1] + dt



        # print("Iterasi ke-", iteration+1)


        # print("route best ", route_best, dist_min_cost[0]+d[int(route_best[-2])-1][0])
        if (dist_min_cost[0]+d[int(route_best[-2])-1][0] < result_distance_best):
            result_route_best = route_best
            result_distance_best = dist_min_cost[0]+d[int(route_best[-2])-1][0]

    print("Route used by ant at the end:")
    print(route)
    print()
    print("Best route is :", result_route_best)
    # print("route best is :", route_best)
    print("Distance traveled:", result_distance_best)
    # print("distance yang ditempuh:", dist_min_cost[0]+d[int(route_best[-2])-1][0])

    return result_route_best, result_distance_best

util.initialization_distance()
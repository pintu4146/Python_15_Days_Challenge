THRESHOLD = 0.7


def analyze_retrieval(*arg: int | float, **metadata: object) -> dict[str, object]:
    """
    provides the stats about the chunk retrieval
    :param arg: similarity scores of the retrieved chunks
    :param metadata: metadata of the retrieved chunks
    :return: dict of the
    """
    sim_min = float('inf')
    sim_max = float('-inf')
    sim_sum = 0.0
    count = 0
    if not arg:
        raise ValueError("provided similarity score is empty")
    for similarity in arg:
        if type(similarity) not in (int, float):
            raise TypeError("some parameter is not of type int | float")
        if not -1 < similarity < 1:
            raise ValueError(f" value of similarity score {similarity} is outside the bound")

        if similarity > sim_max:
            sim_max = similarity
        if similarity < sim_min:
            sim_min = similarity
        if similarity > THRESHOLD:
            count += 1
        sim_sum += similarity

    avg_si_score = sim_sum / len(arg)
    return {
        "total_chunks": len(arg),
        "highest_score": sim_max,
        "lowest_score": sim_min,
        "average_score": avg_si_score,
        "above_threshold": count,
        "metadata": metadata
    }


print(analyze_retrieval(
    0.95, 0.85, 0.75, 0.65, 0.30,
    query_id="Q101",
    embedding_model="embedding-v1",
    collection="medical_documents",
    user_id=101
))

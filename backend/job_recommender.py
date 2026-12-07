
def recommend_jobs(skills, llm):

    prompt = f"""
    You are an expert AI career advisor.

    A student has the following skills:
    {skills}

    Recommend 5 suitable job roles for this student.

    For each job role, explain:
    1. Job title
    2. Why this job suits the student
    3. Required additional skills
    4. One project the student should build

    Also provide a short career improvement plan.

    Use simple language.
    """

    response = llm.invoke(prompt)

    return response.content

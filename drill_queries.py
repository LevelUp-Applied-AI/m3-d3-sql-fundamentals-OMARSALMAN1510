import sqlite3


def top_departments(db_path):
    """
    Returns top 3 departments by total salary.
    Output: [(dept_name, total_salary), ...]
    """
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    query = """
    SELECT d.name, SUM(e.salary) AS total_salary
    FROM departments d
    JOIN employees e ON d.dept_id = e.dept_id
    GROUP BY d.dept_id, d.name
    ORDER BY total_salary DESC
    LIMIT 3
    """

    cursor.execute(query)
    results = cursor.fetchall()

    conn.close()
    return results


def employees_with_projects(db_path):
    """
    Returns all employees with their assigned projects.
    Output: [(employee_name, project_name), ...]
    """
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    query = """
    SELECT e.name, p.name
    FROM employees e
    INNER JOIN project_assignments pa ON e.emp_id = pa.emp_id
    INNER JOIN projects p ON pa.project_id = p.project_id
    """

    cursor.execute(query)
    results = cursor.fetchall()

    conn.close()
    return results


def salary_rank_by_department(db_path):
    """
    Returns employees ranked by salary within each department.
    Output: [(employee_name, dept_name, salary, rank), ...]
    """
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    query = """
    SELECT
        e.name,
        d.name,
        e.salary,
        RANK() OVER (
            PARTITION BY e.dept_id
            ORDER BY e.salary DESC
        ) AS salary_rank
    FROM employees e
    JOIN departments d ON e.dept_id = d.dept_id
    ORDER BY d.name ASC, salary_rank ASC
    """

    cursor.execute(query)
    results = cursor.fetchall()

    conn.close()
    return results
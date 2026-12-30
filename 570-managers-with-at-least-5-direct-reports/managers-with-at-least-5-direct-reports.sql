WITH MgrCounts AS (
    SELECT managerId
    FROM Employee
    WHERE managerId IS NOT NULL
    GROUP BY managerId
    HAVING COUNT(*) >= 5
)
SELECT e.name
FROM Employee AS e
INNER JOIN MgrCounts AS m
  ON e.id = m.managerId;
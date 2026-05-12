class DataAnalyser:
    def __init__(self, students):
        self.students = students
        self.result = {}

    def analyse(self):
        print("Not implemented — use a child class")

    def print_results(self):
        for key, value in self.result.items():
            print(f"{key}: {value}")

    def __str__(self):
        return f"DataAnalyser: base class, {len(self.students)} students"


class TopStudentsAnalyser(DataAnalyser):
    def __init__(self, students):
        super().__init__(students)

    def analyse(self):
        try:
            valid = list(filter(
                lambda s: s.get("GPA", "").strip() != "",
                self.students
            ))

            sorted_students = sorted(
                valid,
                key=lambda s: (
                    float(s["GPA"]),
                    float(s.get("final_exam_score", 0) or 0)
                ),
                reverse=True
            )

            top = sorted_students[:10]

            top_list = []
            for s in top:
                top_list.append({
                    "student_id": s.get("student_id", "N/A"),
                    "GPA": float(s["GPA"]),
                    "final_exam_score": float(s.get("final_exam_score", 0) or 0),
                    "study_hours_per_day": float(s.get("study_hours_per_day", 0) or 0),
                    "country": s.get("country", "N/A"),
                })

            self.result = {
                "total_students": len(self.students),
                "top_10": top_list,
            }
        except Exception as e:
            raise RuntimeError(f"Analysis error: {e}")

    def print_results(self):
        print("=" * 30)
        print("TOP STUDENTS REPORT")
        print("=" * 30)
        super().print_results()
        print("=" * 30)

    def __str__(self):
        return f"TopStudentsAnalyser: Top-10 by GPA, {len(self.students)} students"


class GpaAnalyser(DataAnalyser):
    def __init__(self, students):
        super().__init__(students)

    def analyse(self):
        try:
            gpas = list(filter(
                lambda x: x is not None,
                map(
                    lambda s: float(s["GPA"]) if s.get("GPA", "").strip() != "" else None,
                    self.students
                )
            ))

            high_performers = list(filter(lambda g: g > 3.5, gpas))

            self.result = {
                "total_students": len(self.students),
                "average_gpa": round(sum(gpas) / len(gpas), 2) if gpas else 0,
                "max_gpa": max(gpas) if gpas else 0,
                "min_gpa": min(gpas) if gpas else 0,
                "high_performers": len(high_performers),
            }
        except Exception as e:
            raise RuntimeError(f"GPA analysis error: {e}")

    def print_results(self):
        print("=" * 30)
        print("GPA ANALYSIS REPORT")
        print("=" * 30)
        super().print_results()
        print("=" * 30)

    def __str__(self):
        return f"GpaAnalyser: GPA Statistics, {len(self.students)} students"

from analytics import FileManager, DataLoader, ResultSaver, Report
from analytics.analyser import TopStudentsAnalyser, GpaAnalyser, DataAnalyser


def main():
    fm = FileManager('students.csv')
    try:
        fm.check_file()
    except FileNotFoundError as e:
        print(f"[ERROR] {e}")
        return

    fm.create_output_folder('output')

    dl = DataLoader('students.csv')
    try:
        dl.load()
    except (FileNotFoundError, RuntimeError) as e:
        print(f"[ERROR] {e}")
        return

    dl.preview()

    base = DataAnalyser(dl.students)
    print(base)
    base.analyse()
    print()

    print("-" * 30)
    print("Running all analysers:")
    print("-" * 30)

    sample_10 = dl.students[:10]

    analysers = [
        TopStudentsAnalyser(dl.students),
        GpaAnalyser(sample_10),
    ]

    for a in analysers:
        print(a)
        try:
            a.analyse()
            a.print_results()
        except RuntimeError as e:
            print(f"[ERROR] {e}")
    print()

    main_analyser = TopStudentsAnalyser(dl.students)
    saver = ResultSaver(main_analyser.result, 'output/result.json')
    report = Report(main_analyser, saver)
    report.generate()


if __name__ == '__main__':
    main()

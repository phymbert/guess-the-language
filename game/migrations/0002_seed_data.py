from django.db import migrations


def seed_data(apps, schema_editor):
    QuizSettings = apps.get_model("game", "QuizSettings")
    Snippet = apps.get_model("game", "Snippet")

    QuizSettings.objects.get_or_create(max_time_seconds=300)

    languages = [
        "Python",
        "JavaScript",
        "Java",
        "C#",
        "Go",
        "Rust",
        "Ruby",
        "PHP",
        "C++",
        "TypeScript",
        "Kotlin",
        "Swift",
        "Scala",
        "Haskell",
        "Elixir",
        "C",
        "SQL",
        "Bash",
        "HTML",
        "CSS",
    ]

    templates = {
        "Python": "def add_{n}(a, b):\n    return a + b + {n}\nprint(add_{n}(2, 3))",
        "JavaScript": "const add{n} = (a, b) => a + b + {n};\nconsole.log(add{n}(2, 3));",
        "Java": "class Main{n} {\n  static int add(int a,int b){return a+b+{n};}\n  public static void main(String[] args){System.out.println(add(2,3));}\n}",
        "C#": "using System;\nclass Program{n} { static void Main(){ Console.WriteLine(2+3+{n}); } }",
        "Go": "package main\nimport \"fmt\"\nfunc main(){fmt.Println(2+3+{n})}",
        "Rust": "fn main() {\n    let total = 2 + 3 + {n};\n    println!(\"{}\", total);\n}",
        "Ruby": "def add_{n}(a, b)\n  a + b + {n}\nend\nputs add_{n}(2, 3)",
        "PHP": "<?php\nfunction add{n}($a, $b) { return $a + $b + {n}; }\necho add{n}(2, 3);\n?>",
        "C++": "#include <iostream>\nint main(){\n  std::cout << 2 + 3 + {n};\n}",
        "TypeScript": "const add{n} = (a: number, b: number): number => a + b + {n};\nconsole.log(add{n}(2, 3));",
        "Kotlin": "fun main() {\n  val total = 2 + 3 + {n}\n  println(total)\n}",
        "Swift": "import Foundation\nlet total = 2 + 3 + {n}\nprint(total)",
        "Scala": "object Main{n} {\n  def main(args: Array[String]) = println(2 + 3 + {n})\n}",
        "Haskell": "add{n} a b = a + b + {n}\nmain = print (add{n} 2 3)",
        "Elixir": "add{n} = fn a, b -> a + b + {n} end\nIO.puts(add{n}.(2, 3))",
        "C": "#include <stdio.h>\nint main(){\n  printf(\"%d\", 2 + 3 + {n});\n  return 0;\n}",
        "SQL": "SELECT 2 + 3 + {n} AS total;",
        "Bash": "total=$((2 + 3 + {n}))\necho $total",
        "HTML": "<div class=\"card\">\n  <h1>Devoxx {n}</h1>\n  <p>Guess the language</p>\n</div>",
        "CSS": ".card-{n} {\n  background: #00a86b;\n  color: white;\n}",
    }

    snippets = []
    for lang_index, language in enumerate(languages):
        template = templates[language]
        for n in range(1, 6):
            options = [
                language,
                languages[(lang_index + 1) % len(languages)],
                languages[(lang_index + 2) % len(languages)],
            ]
            shift = n % 3
            options = options[shift:] + options[:shift]
            snippets.append(
                Snippet(
                    title=f"{language} snippet {n}",
                    code=template.replace("{n}", str(n)),
                    option_a=options[0],
                    option_b=options[1],
                    option_c=options[2],
                    correct_language=language,
                )
            )

    Snippet.objects.bulk_create(snippets)


def remove_data(apps, schema_editor):
    QuizSettings = apps.get_model("game", "QuizSettings")
    Snippet = apps.get_model("game", "Snippet")
    QuizSettings.objects.all().delete()
    Snippet.objects.all().delete()


class Migration(migrations.Migration):
    dependencies = [("game", "0001_initial")]

    operations = [
        migrations.RunPython(seed_data, remove_data),
    ]

def android_step_template(step: str) -> str:
    return f'step("""{step}""") {{}}\r\n'


def gen_and_steps(text: str) -> str:
    return "".join(android_step_template(line) for line in text)[:-2]


def and_scenario_template(text: str) -> str:
    return f"""/**
     * Сценарий 1 - В диалоге открытия стола корректные валидации
     */
    @Test
    @NotImplemented("Тест еще не написан")
    fun testScenario_001() {{
        mockAndLaunch(
        ).before {{
        }}.after {{
        }}.run {{
{gen_and_steps(text)}
        }}
    }}
"""


def win_step_template(step: str) -> str:
    return f"\t\t\t// * {step} \r\n"


def gen_win_steps(text: str) -> str:
    return "".join(win_step_template(line) for line in text)[:-2]


def win_scenario_template(text: str) -> str:
    return f"""[Test]
[Explicit]
[Description("Сценарий 1 - описание сценария")]
public void Test001_NameOfAction_Conditions_ExpectedResult()
{{
{gen_win_steps(text)}
}}
"""

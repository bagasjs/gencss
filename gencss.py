from typing import List, Tuple

GENCSS_DEFAULT_DISPLAY_SETTINGS = {
    "sm": 640,
    "md": 768,
    "lg": 1024,
    "xl": 1280,
    # "2xl": 1536,
}
INDENT_SPACE="  "
DEFAULT_RULES = [
    # Display & Layout
    ".flex { display: flex; }",
    ".inline-flex { display: inline-flex; }",
    ".block { display: block; }",
    ".inline-block { display: inline-block; }",
    ".inline { display: inline; }",
    ".hidden { display: none; }",
    ".grid { display: grid; }",

    # Display & Layout: Flexbox
    ".flex-row { flex-direction: row; }",
    ".flex-col { flex-direction: column; }",
    ".flex-row-reverse { flex-direction: row-reverse; }",
    ".flex-col-reverse { flex-direction: column-reverse; }",
    ".flex-wrap { flex-wrap: wrap; }",
    ".flex-nowrap { flex-wrap: nowrap; }",
    ".items-start { align-items: flex-start; }",
    ".items-center { align-items: center; }",
    ".items-end { align-items: flex-end; }",
    ".justify-start { justify-content: flex-start; }",
    ".justify-center { justify-content: center; }",
    ".justify-end { justify-content: flex-end; }",
    ".justify-between { justify-content: space-between; }",
    ".justify-around { justify-content: space-around; }",

    # Positioning
    ".relative { position: relative; }",
    ".absolute { position: absolute; }",
    ".fixed { position: fixed; }"
    ## TODO: Rule based generation 
    ".top-0 { top: 0; }",
    ".left-0 { left: 0; }",
    ".right-0 { right: 0; }",
    ".bottom-0 { bottom: 0; }",

    # Sizing
    ## TODO: Rule based generation for w-[x]
    ".w-full { width: 100%; }",
    ".h-full { height: 100%; }",
    ".w-screen { width: 100vw; }",
    ".h-screen { height: 100vh; }",
    ".min-w-full { min-width: 100%; }",
    ".min-h-screen { min-height: 100vh; }",

    # Typography
    ## TODO: Rule based generation for font size
    ".text-left { text-align: left; }",
    ".text-center { text-align: center; }",
    ".text-right { text-align: right; }",
    ".font-bold { font-weight: bold; }",
    ".font-semibold { font-weight: 600; }",
    ".font-light { font-weight: 300; }",
    ".italic { font-style: italic; }",
    ".underline { text-decoration: underline; }",
    ".uppercase { text-transform: uppercase; }",
    ".capitalize { text-transform: capitalize; }",

    # Overflow and Scroll
    ".overflow-hidden { overflow: hidden; }",
    ".overflow-auto { overflow: auto; }",
    ".overflow-scroll { overflow: scroll; }",

    # Border
    ## TODO: Rule based generation
    ".border { border-width: 1px; border-style: solid; border-color: #e5e7eb; }",
    ".border-0 { border-width: 0; }",
    ".rounded { border-radius: 0.25rem; }",
    ".rounded-md { border-radius: 0.375rem; }",
    ".rounded-lg { border-radius: 0.5rem; }",
    ".rounded-full { border-radius: 9999px; }",
]

class ToCssConfig(object):
    def __init__(self, 
                 css_selector_prefix: str = "",
                 indent: str = "",
                 state: str = "",
                 ):
        self.css_selector_prefix = css_selector_prefix
        self.indent = indent
        self.state = state


class Rule(object):
    def to_css(self, cfg: ToCssConfig)-> List[str]:
        return []

class SpacingRule(Rule):
    def __init__(self, css_class_prefix: str, css_key: str, x: int):
        self.css_class_prefix = css_class_prefix
        self.css_key = css_key
        self.x = x
        self.rem = x*0.25

    def to_css(self, cfg: ToCssConfig):
        csp = f".{cfg.css_selector_prefix}{self.css_class_prefix}"
        value = f"{self.rem}rem"

        return [
            f"{cfg.indent}{csp}-{self.x} {{ {self.css_key}: {value}; }}",
            f"{cfg.indent}{csp}x-{self.x} {{ {self.css_key}-left: {value}; {self.css_key}-right: {value}; }}",
            f"{cfg.indent}{csp}y-{self.x} {{ {self.css_key}-top: {value}; {self.css_key}-bottom: {value}; }}",
            f"{cfg.indent}{csp}l-{self.x} {{ {self.css_key}-left: {value}; }}",
            f"{cfg.indent}{csp}r-{self.x} {{ {self.css_key}-right: {value}; }}",
            f"{cfg.indent}{csp}t-{self.x} {{ {self.css_key}-top: {value}; }}",
            f"{cfg.indent}{csp}b-{self.x} {{ {self.css_key}-bottom: {value}; }}",
        ]

class ColorRule(Rule):
    def __init__(self, css_class_prefix: str, palletes: List[Tuple[int, int, int]]):
        self.css_class_prefix = css_class_prefix
        self.palletes = palletes

    def to_css(self, cfg: ToCssConfig):
        bg_csp = f".{cfg.css_selector_prefix}bg-{self.css_class_prefix}"
        text_csp = f".{cfg.css_selector_prefix}text-{self.css_class_prefix}"
        if len(self.palletes) == 1:
            r, g, b = self.palletes[0]
            return [
                f"{cfg.indent}{bg_csp}{{ background-color: rgb({r}, {g}, {b}); }}"
                f"{cfg.indent}{text_csp}{{ color: rgb({r}, {g}, {b}); }}"
            ]
        else:
            result = []
            for i, (r, g, b) in enumerate(self.palletes):
                result.extend([
                    f"{cfg.indent}{csp}-{i}{{ background-color: rgb({r}, {g}, {b}); }}"
                ])
            return result

class GenCSS(object):
    rules: List[Rule]

    def __init__(self, display_settings: dict[str, int]):
        self.display_settings = display_settings
        self.rules = []
        self.default_rules = DEFAULT_RULES

    def padding(self, x: int):
        self.rules.append(SpacingRule(css_class_prefix="p", css_key="padding", x=x))
    
    def margin(self, x: int):
        self.rules.append(SpacingRule(css_class_prefix="m", css_key="margin", x=x))

    def color(self, name: str, palletes: List[Tuple[int, int, int]]):
        self.rules.append(ColorRule(css_class_prefix=name, palletes=palletes))

    def to_css(self) -> str:
        result = []
        result.extend(self.default_rules)
        for rule in self.rules:
            result.extend(rule.to_css(ToCssConfig()))
        for name, min_width in self.display_settings.items():
            result.append(f"@media (min-width{chr(58)} {min_width}px) {{")
            for rule in self.rules:
                result.extend(rule.to_css(ToCssConfig(css_selector_prefix=f"{name}\\:", indent="  ")))
            result.append(f"}}")
        return "\n".join(result)

def main():
    gen = GenCSS(GENCSS_DEFAULT_DISPLAY_SETTINGS)
    for i in range(11):
        gen.padding(i)
        gen.margin(i)
    for i in range(22):
        x = (i)*4 + 12
        gen.padding(x)
        gen.margin(x)
    gen.color("red", [(255, 0, 0)])
    with open("gen.css", "w") as file:
        file.write(gen.to_css())

if __name__ == "__main__":
    main()

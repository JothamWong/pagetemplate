import argparse
from PIL import Image, ImageDraw

COLOURS = {
    "black": (0,0,0),
    "light_black": (64,64,64),
    "blue": (150,180,255),
    "white": (255,255,255),
}

def create_template(width, height, title, margin, line_spacing, line_color, background_color):
    image = Image.new('RGB', (width, height), background_color)
    draw = ImageDraw.Draw(image)
    # Left margin
    draw.line([(margin, 0), (margin, height)], fill=line_color)
    # Horizontal lines
    for y in range(title, height, line_spacing):
        draw.line([(0, y), (width, y)], fill=line_color)
    
    return image


if __name__ == "__main__":
    args = argparse.ArgumentParser()
    args.add_argument("--width", type=int, default=1000, help="Width of page")
    args.add_argument("--height", type=int, default=1414, help="Height of page")
    args.add_argument("--margin", type=int, default=100, help="Left margin loc")
    args.add_argument("--title", type=int, default=75, help="Height of page")
    args.add_argument("--ls", type=int, default=20, help="Line spacing")
    args.add_argument("--lc", choices=COLOURS.keys(), default="blue", help="Line color")
    args.add_argument("--bc", choices=COLOURS.keys(), default="white",help="Background color")
    args.add_argument("--to", type=str, default="template", help="Filename")
    args.add_argument("--of", type=str, default="pdf", help="Output Format")
    opts = args.parse_args()
    
    template = create_template(
        opts.width,
        opts.height,
        opts.title,
        opts.margin,
        opts.ls,
        COLOURS[opts.lc],
        COLOURS[opts.bc],
    )
    
    output_format = opts.to + "." + opts.of
    template.save(output_format, opts.of)
    
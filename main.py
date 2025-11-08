import yaml
import coffee
import codecs


def get_coffee_roasts(svg, config):
    last_roasts = coffee.getLastRoasts(config['coffee']['gcloud_api_json'], 5)
    for index, roast in enumerate(last_roasts, 1):
        svg = svg.replace('DATE_' + str(index), roast['date'])
        svg = svg.replace('COO_' + str(index), roast['coo'])
        svg = svg.replace('BEAN_' + str(index), roast['bean'] + ' (' + roast['process'] + ')')

    return svg


def generate_image(config = None):
    filename = 'preprocess_coffee.svg'

    svg = codecs.open(filename, 'r', encoding='utf-8').read()
    svg = get_coffee_roasts(svg, config)

    codecs.open('output.svg', 'w', encoding='utf-8').write(svg)


if __name__ == '__main__':
    config = yaml.safe_load(open('config.yml'))    
    generate_image(config)

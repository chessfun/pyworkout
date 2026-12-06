# A common use for tuples is as "records" in many other languages. Displaying
# those records in a table is a standard thing for programs to do. In this
# exercise, we’ll do a bit of both—reading from a list of tuples and turning
# them into formatted output for the user.

# For example, assume we’re in charge of the upcoming G7 summit. We (once
# again) have information about each of the participating countries. This time,
# however, we have a list of tuples, rather than a list of dicts:

COUNTRIES = [
    ('Canada', 9984670, 38250000),
    ('Italy', 301340, 59110000),
    ('United Kingdom', 242495, 67220000),
    ('France', 551695, 67390000),
    ('Germany', 357022, 83200000),
    ('Japan', 377975, 125700000),
    ('United States', 9833517, 331900000),
]

# As part of the press kit handed out at the summit, we need a list of the
# countries that will be participating, as well as their sizes and populations.

# For this exercise, write a Python function, format_sort_records, that takes
# the COUNTRIES list of tuples, and returns a formatted string that has each
# country appear on its own line, with three nicely aligned columns:

# Canada                 9,984,670                38,250,000
# France                   551,695                67,390,000
# Germany                  357,022                83,200,000
# Italy                    301,340                59,110,000
# Japan                    377,975               125,700,000
# United Kingdom           242,495                67,220,000
# United States          9,833,517               331,900,000

# The countries should be presented in alphabetical order, by country name.


from collections import namedtuple
from operator import attrgetter, itemgetter
from collections.abc import Callable
from typing import Literal, cast, Sequence


def format_sort_records(list_of_tuples: list[tuple]) -> str:
    output = []
    template = '{0:15} {1:10,} {2:15,}'
    
    for country in sorted(list_of_tuples, key=itemgetter(0)):
        output.append(template.format(*country))
    return '\n'.join(output)


Country = namedtuple('Country', ['name', 'population', 'area'])
Movie = namedtuple('Movie', ['title', 'length', 'director'])
SortKey = Literal['title', 'length', 'director']


NAMED_COUNTRIES = [
    Country('Canada', 9984670, 38250000),
    Country('Italy', 301340, 59110000),
    Country('United Kingdom', 242495, 67220000),
    Country('France', 551695, 67390000),
    Country('Germany', 357022, 83200000),
    Country('Japan', 377975, 125700000),
    Country('United States', 9833517, 331900000),
]


MOVIES = [
    Movie('Anora', 139, 'Sean Baker'),
    Movie('The Brutalist', 215, 'Brady Corbet'),
    Movie('A Complete Unknown', 141, 'James Mangold'),
    Movie('Conclave', 120, 'Edward Berger'),
    Movie('Dune: Part Two', 166, 'Denis Villeneuve'),
    Movie('Emilia Pérez', 132, 'Jacques Audiard'),
    Movie("I'm Still Here", 137, 'Walter Salles'),
    Movie('Nickel Boys', 140, 'RaMell Ross'),
    Movie('The Substance', 141, 'Coralie Fargeat'),
    Movie('Wicked', 160, 'Jon M. Chu'),
]


def magic_format_sort_records(countries: list[Country]) -> str:

    """If you find tuples annoying because they use numeric indexes, you’re
    not alone! Reimplement this exercise using namedtuple objects, defined in
    the collections module. Many people like to use named tuples because they
    give the right balance between readability and efficiency."""
    
    template = '{name:15} {population:10,} {area:15,}'

    return '\n'.join(
        template.format(
            name=country.name,
            population=country.population,
            area=country.area
        )
        for country in sorted(countries, key=attrgetter('name'))
    )


def magic_format_sort_records_test() -> None:
    test_cases = [
        (
            [
                Country('Ukraine', 37_000_000, 603_628),
                Country('France', 68_000_000, 551_695),
                Country('Germany', 84_000_000, 357_022),
            ],
            'France          68,000,000         551,695\n'
            'Germany         84,000,000         357,022\n'
            'Ukraine         37,000,000         603,628'
        ),
        (
            [
                Country('Japan', 125_000_000, 377_975),
            ],
            'Japan           125,000,000         377,975'
        ),
        (
            [],
            ''
        ),
    ]

    for input_data, expected in test_cases:
        actual = format_sort_records(input_data)
        assert actual == expected, (
            f'\nInput: {input_data}'
            f'\nExpected: {expected!r}'
            f'\nActual: {actual!r}'
        )

    print('All tests [magic_format_sort_records] passed!')


def sort_movies(movies: list[Movie], sort_by: SortKey) -> list[Movie]:
    '''Return movies sorted by the specified field.'''

    sort_keys: dict[SortKey, Callable[[Movie], str | int]] = {
        'title': lambda movie: movie.title.casefold(),
        'length': lambda movie: movie.length,
        'director': lambda movie: movie.director.casefold(),
    }

    return sorted(movies, key=sort_keys[sort_by])


def user_promt() -> None:
    '''Ask the user for a sorting criterion and display movies.'''

    choices: dict[str, SortKey] = {
        '1': 'title',
        '2': 'length',
        '3': 'director',
    }

    print('Sort movies by:')
    print('1. Title')
    print('2. Length')
    print('3. Director')

    while True:
        choice = input('Your choice: ').strip()

        if choice in choices:
            break

        print('Invalid choice. Try again.')

    for movie in sort_movies(MOVIES, choices[choice]):
        print(
            f'{movie.title:<22} '
            f'{movie.length:>3} min  '
            f'{movie.director}'
        )


def sort_movies_test() -> None:
    '''Test movie sorting against predefined expected results.'''

    test_movies = [
        Movie('Zebra', 100, 'John Smith'),
        Movie('Alpha', 200, 'Alice Brown'),
        Movie('Beta', 150, 'David White'),
    ]

    test_cases: list[tuple[SortKey, list[str]]] = [
        (
            'title',
            ['Alpha', 'Beta', 'Zebra'],
        ),
        (
            'length',
            ['Zebra', 'Beta', 'Alpha'],
        ),
        (
            'director',
            ['Alpha', 'Beta', 'Zebra'],
        ),
    ]

    for sort_by, expected in test_cases:
        result = sort_movies(test_movies, sort_by)
        actual = [movie.title for movie in result]

        assert actual == expected, (
            f'{sort_by}: expected {expected}, got {actual}'
        )

    print('All tests [sort_movies_test] passed.')


def ya_sort_movies(movies: Sequence[Movie], fields: str) -> list[Movie]:

    """Extend this exercise by allowing the user to sort by two or three of these
    fields, not just one of them. The user can specify the fields by entering
    them separated by commas; you can use str.split to turn them into a list."""
    
    keys = tuple(field.strip().lower() for field in fields.split(','))

    if not 1 <= len(keys) <= 3:
        raise ValueError('Specify between one and three sort fields')

    if len(set(keys)) != len(keys):
        raise ValueError('Duplicate sort fields are not allowed')

    allowed = set(Movie._fields)

    if not all(key in allowed for key in keys):
        raise ValueError(f'Invalid sort field. Allowed fields: {Movie._fields}')

    sort_keys = cast(tuple[SortKey, ...], keys)

    return sorted(movies, key=attrgetter(*sort_keys))


def ya_sort_movies_test() -> None:
    movies = [
        Movie('Arrival', 116, 'Denis Villeneuve'),
        Movie('Moonlight', 111, 'Barry Jenkins'),
        Movie('La La Land', 128, 'Damien Chazelle'),
        Movie('Manchester by the Sea', 137, 'Kenneth Lonergan'),
        Movie('Hacksaw Ridge', 139, 'Mel Gibson'),
        Movie('Fences', 139, 'Denzel Washington'),
        Movie('Hidden Figures', 127, 'Theodore Melfi'),
        Movie('Lion', 118, 'Garth Davis'),
        Movie('Blade Runner 2049', 164, 'Denis Villeneuve'),
    ]

    cases = [
        (
            'title',
            [
                'Arrival',
                'Blade Runner 2049',
                'Fences',
                'Hacksaw Ridge',
                'Hidden Figures',
                'La La Land',
                'Lion',
                'Manchester by the Sea',
                'Moonlight',
            ]
        ),
        (
            'length',
            [
                'Moonlight',
                'Arrival',
                'Lion',
                'Hidden Figures',
                'La La Land',
                'Manchester by the Sea',
                'Hacksaw Ridge',
                'Fences',
                'Blade Runner 2049',
            ]
        ),
        (
            'length, director',
            [
                'Moonlight',
                'Arrival',
                'Lion',
                'Hidden Figures',
                'La La Land',
                'Manchester by the Sea',
                'Fences',
                'Hacksaw Ridge',
                'Blade Runner 2049',
            ]
        ),
        (
            'director, title',
            [
                'Moonlight',
                'La La Land',
                'Arrival',
                'Blade Runner 2049',
                'Fences',
                'Lion',
                'Manchester by the Sea',
                'Hacksaw Ridge',
                'Hidden Figures',
            ]
        ),
        (
            'length, director, title',
            [
                'Moonlight',
                'Arrival',
                'Lion',
                'Hidden Figures',
                'La La Land',
                'Manchester by the Sea',
                'Fences',
                'Hacksaw Ridge',
                'Blade Runner 2049',
            ]
        ),
    ]

    for fields, expected in cases:
        result = ya_sort_movies(movies, fields)
        actual = [movie.title for movie in result]

        assert actual == expected, (
            f'Failed for {fields!r}: {actual}'
        )

    print('All tests [ya_sort_movies_test] passed.')


def run_tests():
    magic_format_sort_records_test()
    sort_movies_test()
    ya_sort_movies_test()


if __name__ == '__main__':
    run_tests()

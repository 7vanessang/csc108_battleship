"""Student checker for battleship_game_functions.py"""

from checker_generic import (
    check_type,
    check_constants,
    check_mutation,
    check_no_mutation,
    run_pyta,
    TARGET_LEN,
    SEP
)

import pytest

try:
    import battleship_game_functions as bgf
except ImportError:
    pass

PYTA_CONFIG = 'a2_pyta.json'
FILENAME = 'battleship_game_functions.py'

CONSTANTS = {
    'MIN_SHIP_SIZE': 1,
    'MAX_SHIP_SIZE': 10,
    'MAX_GRID_SIZE': 10,
    'EMPTY': '.',
    'UNKNOWN': '-',
    'HIT': 'X',
    'MISS': 'M'
}


################################################################################
################################################################################

class TestChecker:
    """Sanity checker for battleship game functions."""

    def test_valid_cell_indexes_type(self):
        """Verify valid_cell_indexes returns bool."""
        success, result = check_type(bgf.valid_cell_indexes, [2, 9, 10], bool)
        assert success, result

    def test_is_not_given_symbol_type(self):
        """Verify is_not_given_symbol returns bool."""
        unknown = CONSTANTS['UNKNOWN']
        f_g = [['a', unknown], [unknown, 'b']]
        f_g_copy = [['a', unknown], [unknown, 'b']]

        success, result = check_type(
            bgf.is_not_given_symbol,
            [1, 1, f_g, unknown],
            bool
        )
        assert success, result

        success_mut, msg = check_no_mutation(
            bgf.is_not_given_symbol, f_g, f_g_copy
        )
        assert success_mut, msg

    def test_is_win_type(self):
        """Verify is_win returns bool."""
        list1 = [1, 2, 3]
        list1_copy = [1, 2, 3]
        list2 = [1, 2, 3]
        list2_copy = [1, 2, 3]

        success, result = check_type(bgf.is_win, [list1, list2], bool)
        assert success, result

        success_mut1, msg1 = check_no_mutation(bgf.is_win, list1, list1_copy)
        assert success_mut1, msg1

        success_mut2, msg2 = check_no_mutation(bgf.is_win, list2, list2_copy)
        assert success_mut2, msg2

    def test_update_target_grid_type(self):
        """Verify update_target_grid returns None."""
        unknown = CONSTANTS['UNKNOWN']
        empty = CONSTANTS['EMPTY']
        t_g = [[unknown, unknown], [unknown, unknown]]
        t_g_copy = [[unknown, unknown], [unknown, unknown]]
        f_g = [['a', 'b'], ['a', empty]]
        f_g_copy = [['a', 'b'], ['a', empty]]

        success, result = check_type(
            bgf.update_target_grid,
            [1, 1, t_g, f_g],
            type(None)
        )
        assert success, result

        success_mut1, msg1 = check_mutation(
            bgf.update_target_grid, t_g, t_g_copy
        )
        assert success_mut1, msg1

        success_mut2, msg2 = check_no_mutation(
            bgf.update_target_grid, f_g, f_g_copy
        )
        assert success_mut2, msg2

    def test_update_fleet_grid_type(self):
        """Verify update_fleet_grid returns None."""
        empty = CONSTANTS['EMPTY']
        f_g = [[empty, 'a'], [empty, 'a']]
        f_g_copy = [[empty, 'a'], [empty, 'a']]
        ships = ['a']
        ships_copy = ['a']
        h_l = [0]
        h_l_copy = [0]

        success, result = check_type(
            bgf.update_fleet_grid,
            [0, 1, f_g, ships, h_l],
            type(None)
        )
        assert success, result

        success_mut1, msg1 = check_mutation(
            bgf.update_fleet_grid, f_g, f_g_copy
        )
        assert success_mut1, msg1

        success_mut2, msg2 = check_no_mutation(
            bgf.update_fleet_grid, ships, ships_copy
        )
        assert success_mut2, msg2

        success_mut3, msg3 = check_mutation(
            bgf.update_fleet_grid, h_l, h_l_copy
        )
        assert success_mut3, msg3

    def test_get_ship_symbol_count_type(self):
        """Verify get_ship_symbol_count returns int."""
        f_g = [['a', 'b', 'c'], ['b', 'c', 'd'], ['c', 'd', 'e']]
        f_g_copy = [['a', 'b', 'c'], ['b', 'c', 'd'], ['c', 'd', 'e']]

        success, result = check_type(
            bgf.get_ship_symbol_count,
            [f_g, 'c'],
            int
        )
        assert success, result

        success_mut, msg = check_no_mutation(
            bgf.get_ship_symbol_count, f_g, f_g_copy
        )
        assert success_mut, msg

    def test_has_ship_type(self):
        """Verify has_ship returns bool."""
        empty = CONSTANTS['EMPTY']
        f_g = [[empty, 'b', empty], ['a', 'b', empty],
               [empty, empty, empty]]
        f_g_copy = [[empty, 'b', empty], ['a', 'b', empty],
                    [empty, empty, empty]]

        success, result = check_type(
            bgf.has_ship,
            [f_g, 0, 1, 'b', 2],
            bool
        )
        assert success, result

        success_mut, msg = check_no_mutation(bgf.has_ship, f_g, f_g_copy)
        assert success_mut, msg

    def test_validate_symbol_counts_type(self):
        """Verify validate_symbol_counts returns bool."""
        empty = CONSTANTS['EMPTY']
        f_g = [[empty, 'b', empty], [empty, 'b', empty], ['a', 'a', 'a']]
        f_g_copy = [[empty, 'b', empty], [empty, 'b', empty], ['a', 'a', 'a']]
        ships = ['a', 'b']
        ships_copy = ['a', 'b']
        sizes = [3, 2]
        sizes_copy = [3, 2]

        success, result = check_type(
            bgf.validate_symbol_counts,
            [f_g, ships, sizes],
            bool
        )
        assert success, result

        success_mut1, msg1 = check_no_mutation(
            bgf.validate_symbol_counts, f_g, f_g_copy
        )
        assert success_mut1, msg1

        success_mut2, msg2 = check_no_mutation(
            bgf.validate_symbol_counts, ships, ships_copy
        )
        assert success_mut2, msg2

        success_mut3, msg3 = check_no_mutation(
            bgf.validate_symbol_counts, sizes, sizes_copy
        )
        assert success_mut3, msg3

    def test_validate_ship_positions_type(self):
        """Verify validate_ship_positions returns bool."""
        empty = CONSTANTS['EMPTY']
        f_g = [[empty, 'b', empty], [empty, 'b', empty], ['a', 'a', 'a']]
        f_g_copy = [[empty, 'b', empty], [empty, 'b', empty], ['a', 'a', 'a']]
        ships = ['a', 'b']
        ships_copy = ['a', 'b']
        sizes = [3, 2]
        sizes_copy = [3, 2]

        success, result = check_type(
            bgf.validate_ship_positions,
            [f_g, ships, sizes],
            bool
        )
        assert success, result

        success_mut1, msg1 = check_no_mutation(
            bgf.validate_ship_positions, f_g, f_g_copy
        )
        assert success_mut1, msg1

        success_mut2, msg2 = check_no_mutation(
            bgf.validate_ship_positions, ships, ships_copy
        )
        assert success_mut2, msg2

        success_mut3, msg3 = check_no_mutation(
            bgf.validate_ship_positions, sizes, sizes_copy
        )
        assert success_mut3, msg3

    def test_check_constants(self):
        """Values of constants."""
        check_constants(CONSTANTS, bgf)


################################################################################
################################################################################

print(''.center(TARGET_LEN, SEP))
print(' Start: checking coding style '.center(TARGET_LEN, SEP))
run_pyta(FILENAME, PYTA_CONFIG)
print(' End checking coding style '.center(TARGET_LEN, SEP))

print(' Start: checking type contracts '.center(TARGET_LEN, SEP))
pytest.main([
    '--show-capture',
    'no',
    '--disable-warnings',
    '--tb=short',
    __file__,
    "--capture=sys",
    "-W",
    "ignore:Module already imported:pytest.PytestWarning"]
)
print(' End checking type contracts '.center(TARGET_LEN, SEP))

print('\nScroll up to see ALL RESULTS:')
print('  - checking coding style')
print('  - checking type contract\n')

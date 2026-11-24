from __future__ import annotations

from collections import OrderedDict
import logging
from typing import TYPE_CHECKING, Any, Self, override

logger = logging.getLogger(__name__)

from rom24 import game_utils
from rom24 import state_checks

if TYPE_CHECKING:
    from collections.abc import Callable, Mapping
    from typing import Protocol

    class Flag(Protocol):
        """One entry of a flag table: tables.flag_type, const.wiznet_type."""

        @property
        def name(self) -> str: ...

        @property
        def bit(self) -> int: ...

    # A flag table: each flag's name to its entry, in table order.
    type FlagTable = Mapping[str, Flag]

    # What Bit.from_name reads as bits: a number; one name or several (a
    # string of names split on spaces, a list or a tuple); or a Bit, read by
    # its names.
    type BitName = int | str | list[str] | tuple[str, ...] | Bit


class Bit:
    """
    The Bit() class is meant to be a drop-in replacement for the old
    DikuMUD style 'bitflag' variable.  Because DikuMUD was written on
    limited hardware, many techniques were used to try and fit as much
    data as possible into a small amount of memory.

    Rather than using distinct variables, 32 boolean values were
    crammed into a single integer, with each bit being assigned a
    use.  #define'd macros were created to make it somewhat eaasier
    to check, set, and clear them.  And, in Rom and later derivatives,
    functions were made to convert them to and from textual names, so
    they could be stored in area files without worrying about architecture
    changes screwing up the order.

    This class reimplements that concept, but in a more useful way.  You
    can directly use a set of names to set, clear, or check a bit.  You can
    use a list of names to do this for multiples at a time.  You can get back
    the name OR numerical value, and you can still use the numbers if you
    like.
    """

    bits: int
    # A table, or several merged in order. None for a Bit made with no
    # table, or for one a pfile names that is not registered (from_json).
    _flags: FlagTable | list[FlagTable] | list[FlagTable | None] | None

    def __init__(
        self, default: int = 0, flags: FlagTable | list[FlagTable] | list[FlagTable | None] | None = None
    ) -> None:
        """
        The constructor allows you to specify the default value, as
        well as providing an ordered dict which will be used for
        bit position/name to number mapping.

        :param default: An integer of the starting bit values, usually 0.
        :type default: int
        :param flags: An ordered dict holding the name/number mappings used.
        :type flags: OrderedDict
        :return:
        :rtype:
        """
        self.bits = default
        self._flags = flags

    def __add__(self, other: BitName) -> Bit:
        """
        This implements addition between integers and Bit() objects.
        It creates a new Bit() object containing the result.

        :param other: An integer value to be numerically added to self.bits.
        :type other: int
        :return: A new Bit() object with the value added.
        :rtype: Bit
        """
        return Bit(self.bits + self.from_name(other), self.flags)

    def __radd__(self, other: BitName) -> Bit:
        """
        This implements addition between integers and Bit() objects.
        It creates a new Bit() object containing the result.
        This version is for the reversed form, where the right-hand side is
        the Bit() object.

        :param other: An integer value to be numerically added to self.bits.
        :type other: int
        :return: A new Bit() object with the value added.
        :rtype: Bit
        """
        return Bit(self.from_name(other) + self.bits, self.flags)

    def __iadd__(self, other: BitName) -> Self:
        """
        This adds the given integer value to the Bit() object and
        returns the Bit() object with the new value.

        :param other: An integer value to be numerically added to self.bits.
        :type other: int
        :return: A new Bit() object with the value added.
        :rtype: Bit
        """
        self.bits += self.from_name(other)
        return self

    def __sub__(self, other: BitName) -> Bit:
        return Bit(self.bits - self.from_name(other), self.flags)

    def __rsub__(self, other: BitName) -> Bit:
        return Bit(self.from_name(other) - self.bits, self.flags)

    def __isub__(self, other: BitName) -> Self:
        self.bits -= self.from_name(other)
        return self

    def __mul__(self, other: int) -> Bit:
        if isinstance(other, int):
            return Bit(self.bits * other, self.flags)
        raise TypeError(
            "You can only multiply a Bit() value by an integer, not a " + repr(other)
        )

    def __rmul__(self, other: int) -> Bit:
        if isinstance(other, int):
            return Bit(other * self.bits, self.flags)
        raise TypeError(
            "You can only multiply a Bit() value by an integer, not a " + repr(other)
        )

    def __imul__(self, other: int) -> Self:
        if isinstance(other, int):
            self.bits *= other
            return self
        raise TypeError(
            "You can only multiply a Bit() value by an integer, not a " + repr(other)
        )

    def __truediv__(self, other: int) -> Bit:
        if isinstance(other, int):
            return Bit(self.bits // other, self.flags)
        raise TypeError(
            "You can only divide a Bit() value by an integer, not a " + repr(other)
        )

    def __rtruediv__(self, other: int) -> Bit:
        if isinstance(other, int):
            return Bit(other // self.bits, self.flags)
        raise TypeError(
            "You can only divide a Bit() value by an integer, not a " + repr(other)
        )

    def __itruediv__(self, other: int) -> Self:
        if isinstance(other, int):
            self.bits //= other
            return self
        raise TypeError(
            "You can only divide a Bit() value by an integer, not a " + repr(other)
        )

    def __floordiv__(self, other: int) -> Bit:
        if isinstance(other, int):
            return Bit(self.bits // other, self.flags)
        raise TypeError(
            "You can only divide a Bit() value by an integer, not a " + repr(other)
        )

    def __rfloordiv__(self, other: int) -> Bit:
        if isinstance(other, int):
            return Bit(other // self.bits, self.flags)
        raise TypeError(
            "You can only divide a Bit() value by an integer, not a " + repr(other)
        )

    def __ifloordiv__(self, other: int) -> Self:
        if isinstance(other, int):
            self.bits //= other
            return self
        raise TypeError(
            "You can only divide a Bit() value by an integer, not a " + repr(other)
        )

    def __mod__(self, other: int) -> Bit:
        if isinstance(other, int):
            return Bit(self.bits % other, self.flags)
        raise TypeError(
            "You can only get the integer modulo of a Bit() value, not a " + repr(other)
        )

    def __rmod__(self, other: int) -> Bit:
        if isinstance(other, int):
            return Bit(other % self.bits, self.flags)
        raise TypeError(
            "You can only get the integer modulo of a Bit() value, not a " + repr(other)
        )

    def __imod__(self, other: int) -> Self:
        if isinstance(other, int):
            self.bits %= other
            return self
        raise TypeError(
            "You can only get the integer modulo of a Bit() value, not a " + repr(other)
        )

    def __pow__(self, power: int, modulo: int | None = None) -> Bit:
        if isinstance(power, int):
            return Bit(self.bits ** power, self.flags)
        raise TypeError(
            "You can only raise a Bit() value to an integer power, not a " + repr(power)
        )

    def __rpow__(self, power: int, modulo: int | None = None) -> Bit:
        if isinstance(power, int):
            return Bit(power ** self.bits, self.flags)
        raise TypeError(
            "You can only raise a Bit() value to an integer power, not a " + repr(power)
        )

    def __ipow__(self, power: int, modulo: int | None = None) -> Self:
        if isinstance(power, int):
            self.bits **= power
            return self
        raise TypeError(
            "You can only raise a Bit() value to an integer power, not a " + repr(power)
        )

    def __lshift__(self, other: int) -> Bit:
        if isinstance(other, int):
            return Bit(self.bits << other, self.flags)
        raise TypeError(
            "You can only shift a Bit() value by an integer, not a " + repr(other)
        )

    def __rlshift__(self, other: int) -> Bit:
        if isinstance(other, int):
            return Bit(other << self.bits, self.flags)
        raise TypeError(
            "You can only shift a Bit() value by an integer, not a " + repr(other)
        )

    def __ilshift__(self, other: int) -> Self:
        if isinstance(other, int):
            self.bits <<= other
            return self
        raise TypeError(
            "You can only shift a Bit() value by an integer, not a " + repr(other)
        )

    def __rshift__(self, other: int) -> Bit:
        if isinstance(other, int):
            return Bit(self.bits >> other, self.flags)
        raise TypeError(
            "You can only shift a Bit() value by an integer, not a " + repr(other)
        )

    def __rrshift__(self, other: int) -> Bit:
        if isinstance(other, int):
            return Bit(other >> self.bits, self.flags)
        raise TypeError(
            "You can only shift a Bit() value by an integer, not a " + repr(other)
        )

    def __irshift__(self, other: int) -> Self:
        if isinstance(other, int):
            self.bits >>= other
            return self
        raise TypeError(
            "You can only shift a Bit() value by an integer, not a " + repr(other)
        )

    def __and__(self, other: BitName) -> Bit:
        return Bit(self.bits & self.from_name(other), self.flags)

    def __rand__(self, other: BitName) -> Bit:
        return Bit(self.from_name(other) & self.bits, self.flags)

    def __iand__(self, other: BitName) -> Self:
        self.bits &= self.from_name(other)
        return self

    def __xor__(self, other: BitName) -> Bit:
        return Bit(self.bits ^ self.from_name(other), self.flags)

    def __rxor__(self, other: BitName) -> Bit:
        return Bit(self.from_name(other) ^ self.bits, self.flags)

    def __ixor__(self, other: BitName) -> Self:
        self.bits ^= self.from_name(other)
        return self

    def __or__(self, other: BitName) -> Bit:
        return Bit(self.bits | self.from_name(other), self.flags)

    def __ror__(self, other: BitName) -> Bit:
        return Bit(self.from_name(other) | self.bits, self.flags)

    def __ior__(self, other: BitName) -> Self:
        self.bits |= self.from_name(other)
        return self

    def __bool__(self) -> bool:
        return True if self.bits else False

    def __neg__(self) -> Bit:
        return Bit(-self.bits, self.flags)

    def __pos__(self) -> Bit:
        return Bit(+self.bits, self.flags)

    def __abs__(self) -> Bit:
        return Bit(abs(self.bits), self.flags)

    def __int__(self) -> int:
        return self.bits

    def __getattr__(self, name: str) -> int:
        if not name.startswith("is_"):
            raise AttributeError
        flags = self.flags
        flag = state_checks.name_lookup(flags, name[3:])  # ty: ignore[invalid-argument-type] a Bit with no table has no is_ names: name_lookup(None) raises AttributeError, __getattr__'s 'no such attribute', as before
        if not flag:
            raise AttributeError
        return self.is_set(flags[flag].bit)  # ty: ignore[not-subscriptable] flags is a table here: name_lookup just found the name in it

    @property
    def flags(self) -> FlagTable | None:
        flags = OrderedDict()
        if type(self._flags) == list:
            for d in self._flags:
                for k, v in d.items():  # ty: ignore[missing-union-attribute] ty does not narrow type(...) == list, so _flags is a list of tables here; a None in it (a pfile naming an unregistered table) raises AttributeError, as before
                    flags[k] = v
        else:
            flags = self._flags
        return flags  # ty: ignore[invalid-explicit-return] ty does not narrow type(...) == list: a list was merged above, so flags is a table or None

    def set_bit(self, bit: BitName) -> None:
        self.bits |= self.from_name(bit)

    def clear_bit(self, bit: BitName) -> None:
        self.bits &= ~self.from_name(bit)

    def rem_bit(self, bit: BitName) -> None:
        self.bits &= ~self.from_name(bit)

    def is_set(self, bit: BitName) -> int:
        return self.bits & self.from_name(bit)

    def read_bits(self, area: str, default: BitName = 0) -> str | None:
        area, bits = game_utils.read_flags(area)  # ty: ignore[invalid-assignment] dead code (no caller): read_flags gives None for an empty area, and set_bit(None) below raises AttributeError, as before
        self.set_bit(bits)  # ty: ignore[invalid-argument-type] dead code (no caller): bits is None only for an empty area (see above)
        self.set_bit(default)
        return area

    # lets you chose the flag table. so act/plr flags will save correctly.
    def print_flags(self, flags: FlagTable | list[FlagTable] | None) -> str:
        holder = self._flags
        self._flags = flags
        as_str = repr(self)
        self._flags = holder
        return as_str

    def from_name(self, name: BitName) -> int:
        if type(name) is int:
            return name
        elif type(name) is list or type(name) is tuple:
            bitstring = name
        elif isinstance(name, Bit):
            bitstring = repr(name)
        else:
            name = name.strip()  # ty: ignore[missing-union-attribute] the exact-type tests above leave a str here; ty keeps int and list subclasses (a bool raises AttributeError here, as before)
            bitstring = name.split(" ")
        bits = 0
        flags = self.flags
        for tok in flags.values():  # ty: ignore[missing-union-attribute] a Bit with no table reads no name: AttributeError, as before
            if tok.name in bitstring:
                bits += tok.bit
        return bits

    @override
    def __repr__(self) -> str:
        buf = ""
        if not self.flags:
            return buf
        flags = self.flags
        for k, fl in flags.items():
            if self.is_set(fl.bit):
                buf += " %s" % fl.name
        return buf

    def to_json(self, outer_encoder: Callable[[object], Any] | None = None) -> dict[str, dict[str, Any]]:
        """
        This method implements the serialization of a Bit() object
        for the JSON module to use.

        :param outer_encoder:
        :type outer_encoder:
        :return: JSON serialization
        :rtype: str
        """
        if outer_encoder is None:
            # The codec instance.to_json passes in. json.JSONEncoder.default,
            # taken unbound, raised TypeError (wave 7 Task 8).
            from rom24 import instance

            outer_encoder = instance.to_json

        from rom24 import flag_registry

        cls_name = "__class__/" + __name__ + "." + self.__class__.__name__
        ref = flag_registry.name_for(self._flags) if self._flags is not None else None
        if ref is not None:
            # Shared table: store only a name reference, not the whole table.
            return {cls_name: {"bits": outer_encoder(self.bits), "flags_ref": ref}}
        if isinstance(self._flags, list):
            names = [flag_registry.name_for(t) for t in self._flags]
            if names and all(n is not None for n in names):
                return {cls_name: {"bits": outer_encoder(self.bits), "flags_refs": names}}
        return {
            cls_name: {
                "bits": outer_encoder(self.bits),
                "flags": outer_encoder(self.flags),
            }
        }

    @classmethod
    def from_json(cls, data: dict[str, Any], outer_decoder: Callable[[Any], Any] | None = None) -> Bit | dict[str, Any]:
        """
        This class method implements turning a JSON serialization of the data
        from a Bit() class back into an actual Bit() object.

        :param data:
        :type data:
        :param outer_decoder:
        :type outer_decoder:
        :return: Bit() object or unrecognized data
        :rtype:
        """
        if outer_decoder is None:
            # The codec instance.from_json passes in. json.JSONDecoder.decode,
            # taken unbound, raised TypeError (wave 7 Task 8).
            from rom24 import instance

            outer_decoder = instance.from_json

        cls_name = "__class__/" + __name__ + "." + cls.__name__
        if cls_name in data:
            inner = data[cls_name]
            if "flags_ref" in inner:
                from rom24 import flag_registry

                flags = flag_registry.table_for(inner["flags_ref"])
            elif "flags_refs" in inner:
                from rom24 import flag_registry

                flags = [flag_registry.table_for(n) for n in inner["flags_refs"]]
            else:
                flags = outer_decoder(inner.get("flags"))
            return cls(default=outer_decoder(inner["bits"]), flags=flags)
        return data

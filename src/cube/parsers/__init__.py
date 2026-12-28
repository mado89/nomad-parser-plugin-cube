from nomad.config.models.plugins import ParserEntryPoint
from pydantic import Field


class NewParserEntryPoint(ParserEntryPoint):
    parameter: int = Field(0, description='Custom configuration parameter')

    def load(self):
        # from cube.parsers.cubeparser import CubeParser
        from cube.parsers.cubeparser import CubeParser

<<<<<<< ours
        return CubeParser(**self.dict())
=======
        return NewParser(**self.model_dump())
>>>>>>> theirs


parser_entry_point = NewParserEntryPoint(
    name='NewParser',
    description='New parser entry point configuration.',
<<<<<<< ours
    mainfile_name_re='.*dat',
)


class UUParserEntryPoint(ParserEntryPoint):
  def load(self):
    from cube.parsers.uuparser import UUParser

    return UUParser(**self.dict())


uuparser_entry_point = UUParserEntryPoint(
  name='UUParser',
  description='New parser entry point configuration.',
  mainfile_name_re='.*cif',
=======
    mainfile_name_re=r'.*\.newmainfilename',
>>>>>>> theirs
)

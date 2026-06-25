from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class DailyWords(BaseModel):
    word: str
    game_date_dt: Any
    created_at_dt: Optional[Any]=None


class ReadDailyWords(BaseModel):
    word: str
    game_date_dt: Any
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Games(BaseModel):
    user_id: int
    daily_word_id: int
    is_won: int
    completed_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None


class ReadGames(BaseModel):
    user_id: int
    daily_word_id: int
    is_won: int
    completed_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Guesses(BaseModel):
    game_id: int
    attempt_number: int
    word: str
    created_at_dt: Optional[Any]=None


class ReadGuesses(BaseModel):
    game_id: int
    attempt_number: int
    word: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class PlayerStats(BaseModel):
    player_id: int
    current_streak: int
    max_streak: int
    total_wins: int
    total_games_played: int
    last_played_date_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadPlayerStats(BaseModel):
    player_id: int
    current_streak: int
    max_streak: int
    total_wins: int
    total_games_played: int
    last_played_date_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class SharedResults(BaseModel):
    game_id: int
    unique_token: str
    created_at_dt: Optional[Any]=None


class ReadSharedResults(BaseModel):
    game_id: int
    unique_token: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostDailyWords(BaseModel):
    word: str = Field(..., max_length=5)
    game_date_dt: str = Field(..., max_length=100)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutDailyWordsId(BaseModel):
    id: str = Field(..., max_length=100)
    word: str = Field(..., max_length=5)
    game_date_dt: str = Field(..., max_length=100)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlayerStats(BaseModel):
    player_id: Union[int, float] = Field(...)
    current_streak: Union[int, float] = Field(...)
    max_streak: Union[int, float] = Field(...)
    total_wins: Union[int, float] = Field(...)
    total_games_played: Union[int, float] = Field(...)
    last_played_date_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutPlayerStatsId(BaseModel):
    id: str = Field(..., max_length=100)
    player_id: Union[int, float] = Field(...)
    current_streak: Union[int, float] = Field(...)
    max_streak: Union[int, float] = Field(...)
    total_wins: Union[int, float] = Field(...)
    total_games_played: Union[int, float] = Field(...)
    last_played_date_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostSharedResults(BaseModel):
    game_id: Union[int, float] = Field(...)
    unique_token: str = Field(..., max_length=50)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutSharedResultsId(BaseModel):
    id: str = Field(..., max_length=100)
    game_id: Union[int, float] = Field(...)
    unique_token: str = Field(..., max_length=50)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostGames(BaseModel):
    user_id: Union[int, float] = Field(...)
    daily_word_id: Union[int, float] = Field(...)
    is_won: Union[int, float] = Field(...)
    completed_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutGamesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    daily_word_id: Union[int, float] = Field(...)
    is_won: Union[int, float] = Field(...)
    completed_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostGuesses(BaseModel):
    game_id: Union[int, float] = Field(...)
    attempt_number: Union[int, float] = Field(...)
    word: str = Field(..., max_length=5)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutGuessesId(BaseModel):
    id: str = Field(..., max_length=100)
    game_id: Union[int, float] = Field(...)
    attempt_number: Union[int, float] = Field(...)
    word: str = Field(..., max_length=5)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetDailyWordsIdQueryParams(BaseModel):
    """Query parameter validation for get_daily_words_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteDailyWordsIdQueryParams(BaseModel):
    """Query parameter validation for delete_daily_words_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPlayerStatsIdQueryParams(BaseModel):
    """Query parameter validation for get_player_stats_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetSharedResultsIdQueryParams(BaseModel):
    """Query parameter validation for get_shared_results_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetGamesIdQueryParams(BaseModel):
    """Query parameter validation for get_games_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePlayerStatsIdQueryParams(BaseModel):
    """Query parameter validation for delete_player_stats_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetGuessesIdQueryParams(BaseModel):
    """Query parameter validation for get_guesses_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteGamesIdQueryParams(BaseModel):
    """Query parameter validation for delete_games_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteSharedResultsIdQueryParams(BaseModel):
    """Query parameter validation for delete_shared_results_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteGuessesIdQueryParams(BaseModel):
    """Query parameter validation for delete_guesses_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True

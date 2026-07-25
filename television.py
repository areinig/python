class Television:

    MIN_VOLUME = 0
    MAX_VOLUME = 2
    MIN_CHANNEL = 0
    MAX_CHANNEL = 3
    
    def __init__(self) -> None:
        self.__status = False
        self.__muted = False
        self.__volume = Television.MIN_VOLUME
        self.__channel = Television.MIN_CHANNEL
    
    def power(self) -> None:
        '''
        Method to switch the TV status
        '''
        if self.__status:
            self.__status = False
        else:
            self.__status = True
    
    def mute(self) -> None:
        '''
        Method to switch muted on/off
        '''
        if self.__status:
            if self.__muted:
                self.__muted = False
            else:
                self.__muted = True
    
    def channel_up(self) -> None:
        '''
        Method to increase the TV channel
        '''
        if self.__status:
            if self.__channel < Television.MAX_CHANNEL:
                self.__channel += 1
            else:
                self.__channel = Television.MIN_CHANNEL
    
    def channel_down(self) -> None:
        '''
        Method to decrease the TV channel
        '''
        if self.__status:
            if self.__channel > Television.MIN_CHANNEL:
                self.__channel -= 1
            else:
                self.__channel = Television.MAX_CHANNEL
    
    def volume_up(self) -> None:
        '''
        Method to increase the volume
        '''
        if self.__status:
            self.__muted = False
            if self.__volume < Television.MAX_VOLUME:
                self.__volume += 1
    
    def volume_down(self) -> None:
        '''
        Method to decrease the volume
        '''
        if self.__status:
            self.__muted = False
            if self.__volume > Television.MIN_VOLUME:
                self.__volume -= 1
    
    def __str__(self) -> str:
        '''
        Method to display the TV status, channel, and volume
        :return: tv status
        :return: channel
        :return: volume
        '''
        v = 0
        c = 0
        p = False
        
        if self.__muted:
            v = 0
        else:
            v = self.__volume
        
        if self.__status:
            p = True
        
        c = self.__channel
        
        return f"Power = {p}, Channel = {c}, Volume = {v}"
            
        
        
        

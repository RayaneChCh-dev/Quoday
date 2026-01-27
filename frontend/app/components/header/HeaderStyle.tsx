import { StyleSheet } from 'react-native';
import { Colors } from '../../../constants';

export const styles = StyleSheet.create({
    container: {
        backgroundColor: Colors.primary,
        paddingVertical: 12,
        paddingTop: 70,
        paddingHorizontal: 12,
        display: 'flex',
        flexDirection: 'row',
    },
    title: {
        fontSize: 28,
        fontWeight: 'bold',
        fontFamily: 'Playfair_Display',
        fontStyle: 'italic',
        color: Colors.white,
    },
    logo: {
        width: 35,
        height: 35,
        borderRadius: 10,
    },
    logoContainer: {
        flexDirection: 'row',
        alignItems: 'flex-start',
        gap: 10,
        flex: 1,
    },
    actions: {
        flex: 1,
        flexDirection: 'row',
        gap: 12,
        alignItems: 'flex-end',
        justifyContent: 'flex-end',
    },
    actionButton: {
        borderRadius: 12,
        padding: 4,
        flexDirection: 'row',
        alignItems: 'center',
        justifyContent: 'center',
    },
});